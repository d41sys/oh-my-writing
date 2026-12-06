import { readFileSync } from 'node:fs';
import { transformCasesHtml } from './render-markdown.mjs';

// Fills every <div class="pair" data-case> with the full saved texts, at build time, so the page reads with scripting off.
export default {
  plugins: [{
    name: 'saved-runs',
    transformIndexHtml(html) {
      const cases = JSON.parse(readFileSync(new URL('cases.json', import.meta.url), 'utf8'));
      return transformCasesHtml(html, cases);
    },
  }],
};
