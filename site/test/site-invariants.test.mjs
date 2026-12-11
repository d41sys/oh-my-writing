import assert from 'node:assert/strict';
import { mkdtempSync, mkdirSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';
import vm from 'node:vm';
import { collectCaseFiles, readFixtureFiles } from '../collect-cases.mjs';
import { transformCasesHtml } from '../render-markdown.mjs';

const SITE_DIR = new URL('../', import.meta.url);
const REPO_ROOT = new URL('../../', import.meta.url);

test('readFixtureFiles reads noisy-folder-final-report text files and summarizes binary PDF', () => {
  const files = readFixtureFiles('evals/fixtures/noisy-folder-final-report', REPO_ROOT);
  const keys = Object.keys(files);

  assert.equal(keys.length, 17);
  assert.deepEqual(keys, [...keys].sort((a, b) => (a < b ? -1 : a > b ? 1 : 0)));
  assert.match(files['docs/plan-v2-final.md'], /92,000/);
  assert.match(files['docs/budget-final.csv'], /82800/);
  assert.equal(files['docs/migration-vendor-final-invoice.pdf'], '[binary fixture: 1236 bytes]');
});

test('collectCaseFiles supports text extensions, binary summaries, inline files, and ignores .DS_Store', () => {
  const tmp = mkdtempSync(join(tmpdir(), 'omw-fixtures-'));
  try {
    mkdirSync(join(tmp, 'fx', 'sub'), { recursive: true });
    writeFileSync(join(tmp, 'fx', '.DS_Store'), 'junk');
    writeFileSync(join(tmp, 'fx', 'a.txt'), '  hello txt  \n');
    writeFileSync(join(tmp, 'fx', 'b.eml'), 'Subject: Test\n');
    writeFileSync(join(tmp, 'fx', 'c.json'), '{"ok":true}\n');
    writeFileSync(join(tmp, 'fx', 'sub', 'deck.pptx'), Buffer.alloc(42, 0x50));

    const result = collectCaseFiles({ fixtures: 'fx', files: { 'inline.md': 'Inline' } }, tmp);
    assert.deepEqual(result, {
      'inline.md': 'Inline',
      'a.txt': 'hello txt',
      'b.eml': 'Subject: Test',
      'c.json': '{"ok":true}',
      'sub/deck.pptx': '[binary fixture: 42 bytes]',
    });
  } finally {
    rmSync(tmp, { recursive: true, force: true });
  }
});

test('readFixtureFiles rejects path traversal and skips symlinks', () => {
  const tmp = mkdtempSync(join(tmpdir(), 'omw-fixtures-sec-'));
  try {
    const root = join(tmp, 'repo');
    const outside = join(tmp, 'outside');
    mkdirSync(join(root, 'fx', 'sub'), { recursive: true });
    mkdirSync(outside, { recursive: true });
    writeFileSync(join(outside, 'secret.md'), 'TOP SECRET\n');
    writeFileSync(join(root, 'fx', 'ok.md'), 'safe content\n');
    symlinkSync(join(outside, 'secret.md'), join(root, 'fx', 'escape.md'));
    symlinkSync(join(root, 'fx', 'sub'), join(root, 'fx', 'dir.md'));
    symlinkSync(outside, join(root, 'fx-outside-link'));

    assert.throws(() => readFixtureFiles('../outside', root), /escapes repo root/);
    assert.throws(() => readFixtureFiles(outside, root), /escapes repo root/);
    assert.throws(() => readFixtureFiles('fx-outside-link', root), /escapes repo root/);
    assert.deepEqual(readFixtureFiles('fx', root), { 'ok.md': 'safe content' });
  } finally {
    rmSync(tmp, { recursive: true, force: true });
  }
});

test('transformed index.html satisfies ARIA table, region, disclosure, skip-link, and XSS invariants', () => {
  const indexHtml = readFileSync(new URL('index.html', SITE_DIR), 'utf8');
  const cases = JSON.parse(readFileSync(new URL('cases.json', SITE_DIR), 'utf8'));
  const built = transformCasesHtml(indexHtml, cases);

  assert.match(built, /<main id="main" tabindex="-1">/);
  assert.doesNotMatch(built, /href="(?:javascript|data|vbscript):/i);
  assert.doesNotMatch(built, /<input\b/i);

  const mdTags = [...built.matchAll(/<(?:div|pre)\b[^>]*class="md"[^>]*>/g)].map((m) => m[0]);
  assert.ok(mdTags.length > 0, 'expected rendered .md boxes');
  for (const tag of mdTags) {
    assert.match(tag, /\btabindex="0"/, `missing tabindex=0: ${tag}`);
    assert.match(tag, /\brole="region"/, `missing role=region: ${tag}`);
    assert.match(tag, /\baria-label="[^"]+"/, `missing aria-label: ${tag}`);
  }

  const tables = [...built.matchAll(/<table class="compare"[^>]*>[\s\S]*?<\/table>/g)].map((m) => m[0]);
  assert.equal(tables.length, 4, 'expected the skills table and three benchmark tables');
  const count = (html, re) => (html.match(re) ?? []).length;
  for (const tableHtml of tables) {
    const opener = tableHtml.match(/^<table[^>]*>/)[0];
    assert.match(opener, /\brole="table"/, `missing role=table: ${opener}`);
    assert.ok(/\baria-labelledby="[^"]+"/.test(opener) || /<caption>[^<]/.test(tableHtml), `unnamed table: ${opener}`);
    assert.equal(count(tableHtml, /<(?:thead|tbody)\b[^>]*\brole="rowgroup"/g), count(tableHtml, /<(?:thead|tbody)\b/g));
    assert.equal(count(tableHtml, /<tr\b[^>]*\brole="row"/g), count(tableHtml, /<tr\b/g));
    assert.equal(count(tableHtml, /<th\b[^>]*scope="col"[^>]*\brole="columnheader"/g), count(tableHtml, /<th\b[^>]*scope="col"/g));
    assert.equal(count(tableHtml, /<th\b[^>]*scope="row"[^>]*\brole="rowheader"/g), count(tableHtml, /<th\b[^>]*scope="row"/g));
    assert.equal(count(tableHtml, /<td\b[^>]*\brole="cell"/g), count(tableHtml, /<td\b/g));
  }
  const [skillsTable] = tables;
  assert.match(skillsTable, /^<table class="compare"[^>]*\baria-labelledby="compare-title"/);
  assert.equal(count(skillsTable, /role="columnheader"/g), 4);
  assert.equal(count(skillsTable, /role="rowheader"/g), 11);
  assert.equal(count(skillsTable, /role="cell"/g), 33);

  assert.doesNotMatch(built, /<details\s+name="cases"(?:\s|>)/);
  const skillSections = [...built.matchAll(/<section class="skill" id="([^"]+)">([\s\S]*?)<\/section>/g)];
  assert.equal(skillSections.length, 11);
  let openCount = 0;
  for (const [, skill, body] of skillSections) {
    const details = [...body.matchAll(/<details\b([^>]*)>/g)].filter(([, attrs]) => !attrs.includes('class="given"'));
    assert.ok(details.length > 0, `expected case disclosures in ${skill}`);
    for (const [, attrs] of details) {
      assert.match(attrs, new RegExp(`\\bname="cases-${skill}"`), `wrong disclosure group in ${skill}: ${attrs}`);
      if (/\bopen\b/.test(attrs)) openCount += 1;
    }
  }
  assert.equal(openCount, 1);

  assert.match(built, /<summary>Given: docs\/plan-v2-final\.md<\/summary>/);
  assert.match(built, /<summary>Given: docs\/budget-final\.csv<\/summary>/);
  assert.match(built, /<summary>Given: docs\/migration-vendor-final-invoice\.pdf<\/summary>/);
});

test('main.js handles tabs without target.role (Firefox), supports Home/End/Arrow keys, and resets live status', async () => {
  const source = readFileSync(new URL('main.js', SITE_DIR), 'utf8');
  assert.doesNotMatch(source, /event\.target\.role/);

  function makeEl(attrs = {}) {
    const listeners = new Map();
    const el = {
      hidden: Boolean(attrs.hidden),
      tabIndex: attrs.tabIndex ?? 0,
      textContent: attrs.textContent ?? '',
      focused: false,
      attrs: { ...attrs },
      children: [],
      parent: null,
      addEventListener(type, fn) {
        if (!listeners.has(type)) listeners.set(type, []);
        listeners.get(type).push(fn);
      },
      dispatch(type, event) {
        for (const fn of listeners.get(type) ?? []) fn(event);
      },
      getAttribute(name) { return this.attrs[name] ?? null; },
      setAttribute(name, val) { this.attrs[name] = String(val); },
      focus() { this.focused = true; },
      closest(selector) {
        let cur = this;
        while (cur) {
          if (selector === '[role="tab"]' && cur.attrs.role === 'tab') return cur;
          if (selector === '.install' && cur.attrs.class === 'install') return cur;
          cur = cur.parent;
        }
        return null;
      },
      contains(node) {
        let cur = node;
        while (cur) {
          if (cur === this) return true;
          cur = cur.parent;
        }
        return false;
      },
      querySelector(sel) {
        return this.querySelectorAll(sel)[0] ?? null;
      },
      querySelectorAll(sel) {
        const out = [];
        const walk = (n) => {
          for (const c of n.children) {
            if (
              (sel === '[role="tab"]' && c.attrs.role === 'tab') ||
              (sel === 'code' && c.attrs.tag === 'code') ||
              (sel === '[role="status"]' && c.attrs.role === 'status')
            ) out.push(c);
            walk(c);
          }
        };
        walk(this);
        return out;
      },
      append(child) {
        child.parent = this;
        this.children.push(child);
        return child;
      },
    };
    return el;
  }

  const install = makeEl({ class: 'install' });
  const code = install.append(makeEl({ tag: 'code', textContent: 'npx github:d41sys/oh-my-writing' }));
  const copyBtn = install.append(makeEl({ 'data-copy': '', hidden: true }));
  const status = install.append(makeEl({ role: 'status', textContent: '' }));

  const tablist = makeEl({ role: 'tablist', hidden: true });
  const tab1 = tablist.append(makeEl({ role: 'tab', 'aria-controls': 'p1' }));
  const tab2 = tablist.append(makeEl({ role: 'tab', 'aria-controls': 'p2' }));
  const tab2Child = tab2.append(makeEl({ tag: 'span', textContent: 'Benchmark source' }));
  const tab3 = tablist.append(makeEl({ role: 'tab', 'aria-controls': 'p3' }));
  const panels = { p1: makeEl(), p2: makeEl(), p3: makeEl() };

  const rafQueue = [];
  const timeoutQueue = [];
  let nextId = 1;
  let copiedTexts = [];
  let shouldFailCopy = false;

  const sandbox = {
    document: {
      querySelectorAll(sel) {
        if (sel === '[data-copy]') return [copyBtn];
        if (sel === '[role="tablist"]') return [tablist];
        return [];
      },
      getElementById(id) { return panels[id]; },
    },
    navigator: {
      clipboard: {
        async writeText(t) {
          if (shouldFailCopy) throw new Error('denied');
          copiedTexts.push(t);
        },
      },
    },
    requestAnimationFrame(fn) {
      const id = nextId++;
      rafQueue.push({ id, fn, cancelled: false });
      return id;
    },
    cancelAnimationFrame(id) {
      const item = rafQueue.find((r) => r.id === id);
      if (item) item.cancelled = true;
    },
    setTimeout(fn, ms) {
      const id = nextId++;
      timeoutQueue.push({ id, fn, ms, cancelled: false });
      return id;
    },
    clearTimeout(id) {
      const item = timeoutQueue.find((t) => t.id === id);
      if (item) item.cancelled = true;
    },
  };

  vm.runInNewContext(source, sandbox);

  assert.equal(copyBtn.hidden, false);
  assert.equal(tablist.hidden, false);
  assert.equal(tab1.getAttribute('aria-selected'), 'true');
  assert.equal(panels.p1.hidden, false);
  assert.equal(panels.p2.hidden, true);
  assert.equal(tab2.role, undefined);

  tablist.dispatch('click', { target: tab2Child });
  assert.equal(tab2.getAttribute('aria-selected'), 'true');
  assert.equal(tab2.tabIndex, 0);
  assert.equal(tab1.getAttribute('aria-selected'), 'false');
  assert.equal(tab1.tabIndex, -1);
  assert.equal(panels.p2.hidden, false);
  assert.equal(panels.p1.hidden, true);

  const press = (target, key, mods = {}) => {
    let prevented = false;
    tablist.dispatch('keydown', { target, key, ...mods, preventDefault() { prevented = true; } });
    return prevented;
  };

  assert.equal(press(tab2Child, 'End'), true);
  assert.equal(tab3.getAttribute('aria-selected'), 'true');
  assert.equal(tab3.focused, true);

  assert.equal(press(tab3, 'ArrowRight'), true);
  assert.equal(tab1.getAttribute('aria-selected'), 'true');
  assert.equal(tab1.focused, true);

  assert.equal(press(tab1, 'ArrowLeft'), true);
  assert.equal(tab3.getAttribute('aria-selected'), 'true');

  assert.equal(press(tab3, 'Home'), true);
  assert.equal(tab1.getAttribute('aria-selected'), 'true');

  assert.equal(press(tab1, 'Tab'), false);

  tab1.focused = false;
  tab2.focused = false;
  tab3.focused = false;
  assert.equal(press(tab1, 'ArrowLeft', { altKey: true }), false);
  assert.equal(press(tab1, 'ArrowLeft', { metaKey: true }), false);
  assert.equal(press(tab1, 'End', { ctrlKey: true }), false);
  assert.equal(press(tab1, 'ArrowRight', { shiftKey: true }), false);
  assert.equal(tab1.getAttribute('aria-selected'), 'true');
  assert.equal(tab2.getAttribute('aria-selected'), 'false');
  assert.equal(tab3.getAttribute('aria-selected'), 'false');
  assert.equal(tab2.focused, false);
  assert.equal(tab3.focused, false);

  assert.equal(press(tab1, 'ArrowRight'), true);
  assert.equal(tab2.getAttribute('aria-selected'), 'true');
  tab1.focused = false;
  assert.equal(press(tab2, 'Home', { ctrlKey: true }), false);
  assert.equal(tab2.getAttribute('aria-selected'), 'true');
  assert.equal(tab1.getAttribute('aria-selected'), 'false');
  assert.equal(tab1.focused, false);

  const flush = () => new Promise((r) => setImmediate(r));

  status.textContent = 'Command copied.';
  copyBtn.dispatch('click', {});
  await flush();
  assert.deepEqual(copiedTexts, [code.textContent]);
  assert.equal(status.textContent, '', 'must clear before rAF re-announces');
  assert.equal(rafQueue.length, 1);

  copyBtn.dispatch('click', {});
  await flush();
  assert.equal(rafQueue[0].cancelled, true);
  assert.equal(rafQueue[1].cancelled, false);

  rafQueue[1].fn();
  assert.equal(status.textContent, '');
  assert.equal(rafQueue.length, 3);
  assert.equal(timeoutQueue.length, 0);

  copyBtn.dispatch('click', {});
  await flush();
  assert.equal(rafQueue[2].cancelled, true);
  assert.equal(rafQueue[3].cancelled, false);

  rafQueue[3].fn();
  assert.equal(status.textContent, '');
  rafQueue[4].fn();
  assert.equal(status.textContent, 'Command copied.');
  assert.equal(timeoutQueue.length, 1);

  shouldFailCopy = true;
  copyBtn.dispatch('click', {});
  await flush();
  assert.equal(timeoutQueue[0].cancelled, true);
  assert.equal(status.textContent, '');
  rafQueue[5].fn();
  assert.equal(status.textContent, '');
  rafQueue[6].fn();
  assert.equal(status.textContent, 'Clipboard unavailable. Select the command to copy it.');

  timeoutQueue[1].fn();
  assert.equal(status.textContent, '');
});
