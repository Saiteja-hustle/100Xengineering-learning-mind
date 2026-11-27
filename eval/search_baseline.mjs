// The "search" baseline: for each question, the three passages closest in meaning, over the same sources the brain has.
// Every file in raw/ is cut into passages at its headings (long sections are cut again at about 250 words), and each
// passage becomes 384 numbers with gte-small, the model from Lectures 13 and 14. Nothing is written for the model
// in advance: this is search alone. The result is kept in eval/passages.json so the scores can be re-run without
// the course site's repo.
//
//   node eval/search_baseline.mjs ../100x-curriculum      (needs the site repo for its embed script)
import { readFileSync, writeFileSync, mkdtempSync, readdirSync, statSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join, resolve, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = fileURLToPath(new URL('./', import.meta.url)), root = resolve(here, '..');
const site = resolve(process.argv[2] || join(root, '../100x-curriculum'));
const K = 3, MAX = 250;

const walk = d => readdirSync(d).flatMap(f => { const p = join(d, f); return statSync(p).isDirectory() ? walk(p) : (p.endsWith('.md') && f !== 'README.md' ? [p] : []); });
const passages = [];
for (const file of walk(join(root, 'raw')).sort()) {
  const text = readFileSync(file, 'utf8').replace(/^---\n[\s\S]*?\n---\n/, '');
  const title = (/^title: (.*)$/m.exec(readFileSync(file, 'utf8')) || [])[1] || '';
  let head = '', buf = [];
  const flush = () => {
    const paras = buf.join('\n').split(/\n\n+/).map(s => s.trim()).filter(Boolean);
    let cur = [], n = 0, part = 0;
    const emit = () => { if (cur.length) passages.push({ id: relative(root, file) + (head ? ' § ' + head : '') + (part ? ' (' + (part + 1) + ')' : ''), title, text: (head ? head + '\n' : '') + cur.join('\n\n') }); part++; cur = []; n = 0; };
    for (const p of paras) { const w = p.split(/\s+/).length; if (n && n + w > MAX) emit(); cur.push(p); n += w; }
    if (cur.length) emit();
    buf = [];
  };
  for (const line of text.split('\n')) {
    const m = /^#{1,3} (.+)$/.exec(line);
    if (m) { flush(); head = m[1]; } else buf.push(line);
  }
  flush();
}
const questions = JSON.parse(readFileSync(join(here, 'questions.json'), 'utf8'));
const tmp = mkdtempSync(join(tmpdir(), 'brain-'));
writeFileSync(join(tmp, 'in.json'), JSON.stringify(passages.map(p => p.title + '\n' + p.text).concat(questions.map(q => q.q))));
execFileSync('node', ['embed.mjs', join(tmp, 'in.json'), join(tmp, 'out.json')], { cwd: join(site, '_plan/lecture-13'), stdio: ['ignore', 'ignore', 'inherit'], maxBuffer: 1 << 30 });
const vecs = JSON.parse(readFileSync(join(tmp, 'out.json'), 'utf8')), qv = vecs.slice(passages.length);
const top3 = {};
questions.forEach((q, i) => {
  top3[q.id] = passages.map((p, j) => ({ p, s: vecs[j].reduce((a, x, d) => a + x * qv[i][d], 0) })).sort((a, b) => b.s - a.s).slice(0, K)
    .map(h => ({ id: h.p.id, text: h.p.text, score: Math.round(h.s * 1000) / 1000 }));
});
const words = passages.reduce((a, p) => a + p.text.split(/\s+/).length, 0);
writeFileSync(join(here, 'passages.json'), JSON.stringify({ pile: { passages: passages.length, words, model: 'Xenova/gte-small', k: K, built: new Date().toISOString().slice(0, 10) }, top3 }, null, 1));
console.log('wrote eval/passages.json:', passages.length, 'passages,', words, 'words,', questions.length, 'questions');
