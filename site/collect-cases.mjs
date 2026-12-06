// Copies the texts the page shows out of the benchmark (evals/results is not in git) into cases.json.
// Run from site/ after changing a data-case or data-run in index.html: node collect-cases.mjs
import { existsSync, readdirSync, readFileSync, realpathSync, statSync, writeFileSync } from 'node:fs';
import { extname, isAbsolute, join, relative, resolve, sep } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const REPO_ROOT = fileURLToPath(new URL('../', import.meta.url));
const TEXT_FIXTURE_EXTS = new Set(['.md', '.txt', '.csv', '.eml', '.json']);
const SKIP_DIRS = new Set(['.git', '__pycache__', 'node_modules']);

function isContained(rootDir, targetPath) {
  const rel = relative(rootDir, targetPath);
  return rel === '' || (rel !== '..' && !rel.startsWith(`..${sep}`) && !isAbsolute(rel));
}

function walkFiles(baseDir, dir, out) {
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    if (entry.name === '.DS_Store' || entry.isSymbolicLink()) continue;
    const fullPath = join(dir, entry.name);
    if (entry.isDirectory()) {
      if (!SKIP_DIRS.has(entry.name)) walkFiles(baseDir, fullPath, out);
    } else if (entry.isFile()) {
      const rel = relative(baseDir, fullPath).split(sep).join('/');
      out.push([rel, fullPath]);
    }
  }
}

export function readFixtureFiles(fixturesPath, repoRoot = REPO_ROOT) {
  if (!fixturesPath) return {};
  const rootDir = repoRoot instanceof URL ? fileURLToPath(repoRoot) : repoRoot;
  const realRoot = realpathSync(rootDir);
  const fixtureDir = resolve(realRoot, fixturesPath);
  if (!isContained(realRoot, fixtureDir)) {
    throw new Error(`fixtures path escapes repo root: ${fixturesPath}`);
  }
  if (!existsSync(fixtureDir)) {
    throw new Error(`fixtures directory not found: ${fixturesPath}`);
  }
  const realFixtureDir = realpathSync(fixtureDir);
  if (!isContained(realRoot, realFixtureDir)) {
    throw new Error(`fixtures path escapes repo root: ${fixturesPath}`);
  }
  const entries = [];
  walkFiles(realFixtureDir, realFixtureDir, entries);
  entries.sort(([a], [b]) => (a < b ? -1 : a > b ? 1 : 0));
  const files = {};
  for (const [rel, fullPath] of entries) {
    if (TEXT_FIXTURE_EXTS.has(extname(rel).toLowerCase())) {
      files[rel] = readFileSync(fullPath, 'utf8').trim();
    } else {
      files[rel] = `[binary fixture: ${statSync(fullPath).size} bytes]`;
    }
  }
  return files;
}

export function collectCaseFiles(spec, repoRoot = REPO_ROOT) {
  return {
    ...(spec.files ?? {}),
    ...(spec.fixtures ? readFixtureFiles(spec.fixtures, repoRoot) : {}),
  };
}

function main() {
  const evalsRoot = new URL('../evals/', import.meta.url);
  const read = (path) => readFileSync(new URL(path, evalsRoot), 'utf8').trim();
  const html = readFileSync(new URL('index.html', import.meta.url), 'utf8');
  const cases = {};

  for (const [, id, run] of html.matchAll(/data-case="([^"]+)" data-run="([^"]+)"/g)) {
    const spec = JSON.parse(read(`cases/${id}.json`));
    const [results, rep] = run.split('/');
    const dir = (arm) => `results/${results}/runs/${id.replace('/', '__')}__omp__${arm}__${rep}/workspace/`;
    // The questions file sits beside the output; an arm that saved none gets no key.
    const asked = (arm) => {
      const path = dir(arm) + spec.output.replace(/[^/]+$/, 'open-questions.md');
      return existsSync(new URL(path, evalsRoot)) ? read(path) : undefined;
    };
    cases[id] = {
      description: spec.description,
      checks: spec.checks,
      files: collectCaseFiles(spec, REPO_ROOT),
      without: read(dir('baseline') + spec.output),
      withoutQuestions: asked('baseline'),
      with: read(dir('skill') + spec.output),
      withQuestions: asked('skill'),
    };
  }

  writeFileSync(new URL('cases.json', import.meta.url), JSON.stringify(cases, null, 1) + '\n');
  console.log(`${Object.keys(cases).length} cases written to cases.json`);
}

if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  main();
}
