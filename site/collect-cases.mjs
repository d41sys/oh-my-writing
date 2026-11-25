import { existsSync, readFileSync, writeFileSync } from 'node:fs';

const root = new URL('../evals/', import.meta.url);
const read = (path) => readFileSync(new URL(path, root), 'utf8').trim();
const html = readFileSync(new URL('index.html', import.meta.url), 'utf8');
const cases = {};

for (const [, id, run] of html.matchAll(/data-case="([^"]+)" data-run="([^"]+)"/g)) {
  const spec = JSON.parse(read(`cases/${id}.json`));
  const [results, rep] = run.split('/');
  const dir = (arm) => `results/${results}/runs/${id.replace('/', '__')}__omp__${arm}__${rep}/workspace/`;
  const asked = (arm) => {
    const path = dir(arm) + spec.output.replace(/[^/]+$/, 'open-questions.md');
    return existsSync(new URL(path, root)) ? read(path) : undefined;
  };
  cases[id] = {
    description: spec.description, checks: spec.checks, files: spec.files ?? {},
    without: read(dir('baseline') + spec.output), withoutQuestions: asked('baseline'),
    with: read(dir('skill') + spec.output), withQuestions: asked('skill'),
  };
}

writeFileSync(new URL('cases.json', import.meta.url), JSON.stringify(cases, null, 1) + '\n');
console.log(`${Object.keys(cases).length} cases written to cases.json`);
