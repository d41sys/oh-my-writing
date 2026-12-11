import { readFileSync } from 'node:fs';
import { transformCasesHtml } from './render-markdown.mjs';

export default {
  plugins: [{
    name: 'saved-runs',
    transformIndexHtml(html) {
      const cases = JSON.parse(readFileSync(new URL('cases.json', import.meta.url), 'utf8'));
      return transformCasesHtml(html, cases);
    },
  }],
};
