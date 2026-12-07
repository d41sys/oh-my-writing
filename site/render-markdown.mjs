import { Marked } from 'marked';

export const esc = (text) => String(text).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
export const escAttr = (text) => esc(text).replace(/"/g, '&quot;');

const decodeForSchemeCheck = (value) => value
  .replace(/&#x([0-9a-f]+);?/gi, (_, hex) => {
    const code = Number.parseInt(hex, 16);
    return Number.isFinite(code) && code >= 0 && code <= 0x10ffff ? String.fromCodePoint(code) : '';
  })
  .replace(/&#(\d+);?/g, (_, dec) => {
    const code = Number.parseInt(dec, 10);
    return Number.isFinite(code) && code >= 0 && code <= 0x10ffff ? String.fromCodePoint(code) : '';
  })
  .replace(/&colon;/gi, ':')
  .replace(/&tab;/gi, '\t')
  .replace(/&newline;/gi, '\n')
  .replace(/&sol;/gi, '/')
  .replace(/&bsol;/gi, '\\');

export function sanitizeHref(href) {
  if (typeof href !== 'string') return null;
  const trimmed = href.trim();
  if (!trimmed) return null;
  const decoded = decodeForSchemeCheck(trimmed);
  if (/[\u0000-\u001f\u007f]/.test(trimmed) || /[\u0000-\u001f\u007f]/.test(decoded)) return null;
  const inspected = decoded.trim();
  if (trimmed.startsWith('#') && inspected.startsWith('#')) return trimmed;
  if (/^[/\\]{2}/.test(inspected) || /^[/\\]{2}/.test(trimmed)) return null;
  if (/^[^/?#]*:/.test(inspected) || /^[^/?#]*:/.test(trimmed)) {
    return /^(https?|mailto):/i.test(trimmed) && /^(https?|mailto):/i.test(inspected) ? trimmed : null;
  }
  return trimmed;
}

const md = new Marked({
  renderer: {
    // The page owns h1 to h3, so a saved "# Title" becomes h4 and deeper levels follow.
    heading({ tokens, depth }) {
      const h = `h${Math.min(6, depth + 3)}`;
      return `<${h}>${this.parser.parseInline(tokens)}</${h}>`;
    },
    // Saved text is shown, never run: raw HTML prints as text and an image prints as its alt text.
    html: ({ text }) => esc(text),
    image: ({ text }) => esc(text),
    checkbox: ({ checked }) => (checked ? '[x] ' : '[ ] '),
    link({ href, title, tokens, text }) {
      const safeHref = sanitizeHref(href);
      if (!safeHref) return esc(text ?? '');
      const label = tokens?.length ? this.parser.parseInline(tokens) : esc(text ?? '');
      const titleAttr = title ? ` title="${escAttr(title)}"` : '';
      return `<a href="${escAttr(safeHref)}"${titleAttr}>${label}</a>`;
    },
  },
});

export const renderMarkdown = (text) => md.parse(text);

// tabindex: a long text scrolls inside its box, so the keyboard must be able to reach it.
export const renderBody = (name, text, regionLabel) => {
  const attrs = `class="md" tabindex="0" role="region" aria-label="${escAttr(regionLabel)}"`;
  return name.endsWith('.md')
    ? `<div ${attrs}>${renderMarkdown(text)}</div>`
    : `<pre ${attrs}>${esc(text)}</pre>`;
};

const renderDoc = (cls, label, text, questions) =>
  `<figure class="${cls}"><figcaption>${esc(label)}</figcaption>${renderBody('.md', text, `${label} output`)}${
    questions ? `<p class="tag">Saved beside it: open-questions.md</p>${renderBody('.md', questions, `${label} open questions`)}` : ''}</figure>`;

export function transformCasesHtml(html, cases) {
  let n = 0;
  return html.replace(/<div class="pair" data-case="([^"]+)" data-run="[^"]+"><\/div>/g, (_, id) => {
    const c = cases[id];
    if (!c) throw new Error(`cases.json has no ${id}; run node collect-cases.mjs`);
    n += 1;
    const sources = Object.entries(c.files).map(([name, text]) =>
      `<details class="given"><summary>Given: ${esc(name)}</summary>${renderBody(name, text.trim(), `Given file: ${name}`)}</details>`).join('');
    // A check without a note shows its own settings, so no rule is hidden.
    const checks = c.checks.map(({ type, note, ...rest }) =>
      `<li><code>${esc(type)}</code> ${esc(note ?? JSON.stringify(rest))}</li>`).join('');
    const same = c.without === c.with ? '<p class="trace">The two saved texts are identical.</p>' : '';
    // Without scripting the tab row stays hidden and both panels show, one after the other.
    return `<div class="views">
<div class="tabs" role="tablist" aria-label="Views of this case" hidden>
<button type="button" role="tab" id="tab-${n}-a" aria-controls="panel-${n}-a" aria-selected="true">Comparison</button>
<button type="button" role="tab" id="tab-${n}-b" aria-controls="panel-${n}-b" aria-selected="false" tabindex="-1">Benchmark source</button>
</div>
<div role="tabpanel" id="panel-${n}-a" aria-labelledby="tab-${n}-a"><div class="pair">${renderDoc('without', 'Without the skill', c.without, c.withoutQuestions)}${renderDoc('output', 'With the skill', c.with, c.withQuestions)}</div>${same}</div>
<div role="tabpanel" id="panel-${n}-b" aria-labelledby="tab-${n}-b"><p class="tag">What this benchmark case tests</p><p>${esc(c.description)}</p>${sources}<p class="tag">Checks the grader runs on the saved file</p><ul class="checks">${checks}</ul></div>
</div>`;
  });
}
