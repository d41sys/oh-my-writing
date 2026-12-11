import assert from 'node:assert/strict';
import test from 'node:test';
import { renderBody, renderMarkdown, sanitizeHref, transformCasesHtml } from '../render-markdown.mjs';

test('sanitizeHref blocks disallowed and obfuscated schemes', () => {
  const blocked = [
    '',
    '   ',
    'javascript:alert(1)',
    'JAVASCRIPT:alert(1)',
    '  javascript:alert(1)  ',
    'java\tscript:alert(1)',
    'java\nscript:alert(1)',
    'java\rscript:alert(1)',
    '\u0001javascript:alert(1)',
    '&#106;avascript&#58;alert(1)',
    '&#x6a;avascript&#x3a;alert(1)',
    'java&#9;script:alert(1)',
    '&colon;alert(1)',
    'data:text/html,<script>alert(1)</script>',
    'DATA:text/html;base64,PHNjcmlwdD4=',
    'vbscript:msgbox(1)',
    'javascript://%0aalert(1)',
    '//evil.example/payload',
    '\\\\evil.example\\payload',
    '/\\evil.com/p',
    '\\/evil.com/p',
    '&#47;\\evil.com/p',
    '&#92;/evil.com/p',
    '&sol;&sol;evil.com',
    '&sol;\\evil.com/p',
    '&bsol;/evil.com/p',
    '&tab;docs/a.md',
    '&#x09;https://example.com',
    'docs/a.md&#10;',
    'https://example.com&#10;',
    '&newline;#top',
    'file:///etc/passwd',
    'https&#58;//example.com',
  ];

  for (const href of blocked) {
    assert.equal(sanitizeHref(href), null, `expected blocked href: ${JSON.stringify(href)}`);
  }
});

test('sanitizeHref allows http, https, mailto, fragment, and relative URLs', () => {
  const allowed = [
    ['http://example.com', 'http://example.com'],
    ['https://example.com/a?x=1&y=2#top', 'https://example.com/a?x=1&y=2#top'],
    ['HTTPS://EXAMPLE.COM/path', 'HTTPS://EXAMPLE.COM/path'],
    ['mailto:person@example.com', 'mailto:person@example.com'],
    ['#section-1', '#section-1'],
    ['docs/plan-v2.md', 'docs/plan-v2.md'],
    ['./guide.md', './guide.md'],
    ['../README.md', '../README.md'],
    ['/relative/path?x=1', '/relative/path?x=1'],
    ['dir/file:with-colon.md', 'dir/file:with-colon.md'],
    ['  https://example.com/trimmed  ', 'https://example.com/trimmed'],
  ];

  for (const [input, expected] of allowed) {
    assert.equal(sanitizeHref(input), expected, `expected allowed href: ${JSON.stringify(input)}`);
  }
});

test('renderMarkdown renders disallowed links as escaped plain text and allows safe links', () => {
  const blockedInputs = [
    '[click](javascript:alert(1))',
    '[click](JAVASCRIPT:alert(1))',
    '[click](<java\tscript:alert(1)>)',
    '[click](&#106;avascript&#58;alert(1))',
    '[click](data:text/html,<script>alert(1)</script>)',
    '[click](vbscript:msgbox(1))',
    '[click](/\\evil.com/p)',
    '[click](\\\\/evil.com/p)',
    '[click](&sol;&sol;evil.com)',
    '[click](&tab;docs/a.md)',
    '[click](https://example.com&#10;)',
    '<javascript:alert(1)>',
    '[<script>x</script>](javascript:alert(1))',
  ];

  for (const input of blockedInputs) {
    const out = renderMarkdown(input);
    assert.doesNotMatch(out, /<a\b/i, `unexpected anchor for ${input}: ${out}`);
    assert.doesNotMatch(out, /<script/i, `unescaped script for ${input}: ${out}`);
  }

  const labelEscaped = renderMarkdown('[<b>bad</b>](javascript:alert(1))');
  assert.match(labelEscaped, /&lt;b&gt;bad&lt;\/b&gt;/);
  const mixedSlashEscaped = renderMarkdown('[<b>a</b>](/\\evil.com/p) [<b>b</b>](\\\\/evil.com/p)');
  assert.doesNotMatch(mixedSlashEscaped, /<a\b/i);
  assert.match(mixedSlashEscaped, /&lt;b&gt;a&lt;\/b&gt; &lt;b&gt;b&lt;\/b&gt;/);

  const safeHtml = renderMarkdown(
    '[Site](https://example.com/?a=1&b=2 "Quote \\"here\\"") [Mail](mailto:a@b.com) [Top](#top) [Doc](docs/a.md)'
  );
  assert.match(safeHtml, /<a href="https:\/\/example\.com\/\?a=1&amp;b=2" title="Quote &quot;here&quot;">Site<\/a>/);
  assert.match(safeHtml, /<a href="mailto:a@b\.com">Mail<\/a>/);
  assert.match(safeHtml, /<a href="#top">Top<\/a>/);
  assert.match(safeHtml, /<a href="docs\/a\.md">Doc<\/a>/);
});

test('renderMarkdown escapes raw HTML and images and shifts heading depth by +3', () => {
  const out = renderMarkdown('# Top\n\n#### Deep\n\n<div>raw</div>\n\n![alt text](https://example.com/img.png)');
  assert.match(out, /<h4>Top<\/h4>/);
  assert.match(out, /<h6>Deep<\/h6>/);
  assert.match(out, /&lt;div&gt;raw&lt;\/div&gt;/);
  assert.doesNotMatch(out, /<img\b/i);
  assert.match(out, /alt text/);
});

test('renderMarkdown renders GFM task list checkboxes as plain text without input elements', () => {
  const out = renderMarkdown('- [x] done\n- [ ] todo');
  assert.doesNotMatch(out, /<input\b/i);
  assert.match(out, /<li>\[x\] done<\/li>/);
  assert.match(out, /<li>\[ \] todo<\/li>/);
});

test('renderBody and transformCasesHtml assign role="region" and aria-label to every .md[tabindex="0"]', () => {
  const mdBox = renderBody('notes.md', 'Hello', 'Given file: notes.md');
  assert.match(mdBox, /^<div class="md" tabindex="0" role="region" aria-label="Given file: notes\.md">/);

  const preBox = renderBody('budget.csv', 'a,b\n1,2', 'Given file: "budget".csv');
  assert.match(preBox, /^<pre class="md" tabindex="0" role="region" aria-label="Given file: &quot;budget&quot;\.csv">/);

  const html = transformCasesHtml(
    '<div class="pair" data-case="demo/one" data-run="r/1"></div>',
    {
      'demo/one': {
        description: 'Demo case',
        checks: [{ type: 'regex', note: 'checks something' }],
        files: {
          'docs/plan.md': '# Plan\n\n[bad](javascript:alert(1))',
          'docs/data.csv': 'k,v\na,1',
        },
        without: 'Without text',
        withoutQuestions: 'Q1?',
        with: 'With text',
        withQuestions: 'Q2?',
      },
    },
  );

  assert.doesNotMatch(html, /href="javascript:/i);
  const mdTags = [...html.matchAll(/<(div|pre)\b[^>]*class="md"[^>]*>/g)].map((m) => m[0]);
  assert.equal(mdTags.length, 6);
  for (const tag of mdTags) {
    assert.match(tag, /\btabindex="0"/, `missing tabindex=0 on ${tag}`);
    assert.match(tag, /\brole="region"/, `missing role=region on ${tag}`);
    assert.match(tag, /\baria-label="[^"]+"/, `missing aria-label on ${tag}`);
  }
});
