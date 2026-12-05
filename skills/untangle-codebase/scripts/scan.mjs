#!/usr/bin/env node
// untangle-codebase scan: read-only map of a JS/TS project. No network, no deps.
import fs from 'node:fs'; import path from 'node:path';
const args = process.argv.slice(2);
const root = path.resolve(args.find((a) => !a.startsWith('--')) || '.');
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const srcDir = path.join(root, opt('--src', fs.existsSync(path.join(root, 'src')) ? 'src' : '.'));
const outFile = opt('--out', null);
const SKIP = /(^|\/)(node_modules|\.git|dist|build|\.next|\.expo|ios|android|coverage|out|web-build|graphify-out|\.turbo)(\/|$)/;
const EXT = ['.ts', '.tsx', '.js', '.jsx', '.mjs', '.cjs'];
const files = [];
(function walk(d) { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, e.name); const r = path.relative(root, p); if (SKIP.test(r) || e.name.startsWith('.!')) continue; if (e.isDirectory()) walk(p); else if (EXT.includes(path.extname(e.name)) && !e.name.endsWith('.d.ts')) files.push(p); } })(srcDir);
const text = new Map(files.map((f) => [f, fs.readFileSync(f, 'utf8')]));
const rel = (f) => path.relative(root, f);
// alias '@/x' -> src/x (tsconfig paths)
let alias = { '@/': srcDir + '/' };
try { const tc = JSON.parse(fs.readFileSync(path.join(root, 'tsconfig.json'), 'utf8').replace(/\/\/.*$/gm, '')); const ps = tc.compilerOptions?.paths || {}; alias = {}; for (const [k, v] of Object.entries(ps)) alias[k.replace('*', '')] = path.join(root, tc.compilerOptions.baseUrl || '.', v[0].replace('*', '')); if (!Object.keys(alias).length) alias = { '@/': srcDir + '/' }; } catch {}
const resolve = (from, spec) => {
  let base = null;
  if (spec.startsWith('.')) base = path.resolve(path.dirname(from), spec);
  else for (const [a, t] of Object.entries(alias)) if (spec.startsWith(a)) base = path.join(t, spec.slice(a.length));
  if (!base) return [];
  const out = [];
  for (const c of [base, ...EXT.flatMap((e) => [base + e, base + '.web' + e, base + '.native' + e, base + '.ios' + e, base + '.android' + e]), ...EXT.map((e) => path.join(base, 'index' + e))]) if (text.has(c)) out.push(c);
  return out;
};
const IMP = /(?:import|export)\s[^'"]*?from\s*['"]([^'"]+)['"]|import\(\s*['"]([^'"]+)['"]\s*\)|require\(\s*['"]([^'"]+)['"]\s*\)|import\s+['"]([^'"]+)['"]/g;
const deps = new Map(), importedBy = new Map(files.map((f) => [f, 0])), namesUsed = new Map();
for (const f of files) {
  const s = text.get(f), set = new Set();
  for (const m of s.matchAll(IMP)) { const spec = m[1] || m[2] || m[3] || m[4]; for (const t of resolve(f, spec)) { set.add(t); importedBy.set(t, importedBy.get(t) + 1); } }
  deps.set(f, set);
}
// cycles (Tarjan SCC)
let idx = 0; const st = [], on = new Set(), ix = new Map(), low = new Map(), sccs = [];
const strong = (v) => { ix.set(v, idx); low.set(v, idx++); st.push(v); on.add(v); for (const w of deps.get(v)) { if (!ix.has(w)) { strong(w); low.set(v, Math.min(low.get(v), low.get(w))); } else if (on.has(w)) low.set(v, Math.min(low.get(v), ix.get(w))); } if (low.get(v) === ix.get(v)) { const c = []; let w; do { w = st.pop(); on.delete(w); c.push(w); } while (w !== v); if (c.length > 1) sccs.push(c); } };
for (const f of files) if (!ix.has(f)) strong(f);
// entry points / routes
const isEntry = (f) => { const r = rel(f); return /(^|\/)(app|pages)\//.test(r) || /(^|\/)(index|App|_layout|main|server|middleware)\.[^/]+$/.test(r) || /\.(config|setup)\.[^/]+$/.test(r) || /\.(test|spec)\./.test(r) || /(^|\/)(scripts|backend|e2e|__tests__)\//.test(r); };
const twin = (f) => { const b = f.replace(/\.(web|native|ios|android)(\.[a-z]+)$/, '$2'); return b !== f && files.some((g) => g !== f && g.replace(/\.(web|native|ios|android)(\.[a-z]+)$/, '$2') === b && importedBy.get(g) > 0); };
const deadFiles = files.filter((f) => importedBy.get(f) === 0 && !isEntry(f) && !twin(f));
// unused exports
const all = [...text.values()].join('\n');
const deadExports = [];
for (const f of files) { if (isEntry(f)) continue; for (const m of text.get(f).matchAll(/export\s+(?:async\s+)?(?:function|const|let|class|type|interface|enum)\s+([A-Za-z0-9_]+)/g)) { const n = m[1]; const re = new RegExp('\\b' + n + '\\b', 'g'); const count = (all.match(re) || []).length; const own = (text.get(f).match(re) || []).length; if (count - own === 0 && own <= 1) deadExports.push(`${rel(f)} · ${n}`); } }
// duplicates: 8-line windows of non-trivial lines
const win = 8, seen = new Map();
for (const f of files) { const L = text.get(f).split('\n').map((l) => l.trim()); for (let i = 0; i + win <= L.length; i++) { const w = L.slice(i, i + win); if (w.filter((l) => l.length > 12 && !/^(import|\/\/|\*|\}|\{|\)|<\/)/.test(l)).length < 6) continue; const k = w.join('\n'); if (!seen.has(k)) seen.set(k, []); seen.get(k).push(`${rel(f)}:${i + 1}`); } }
const dups = []; const usedLoc = new Set();
for (const [, locs] of seen) { const fs2 = new Set(locs.map((l) => l.split(':')[0])); if (fs2.size > 1 && !locs.some((l) => usedLoc.has(l))) { dups.push(locs); locs.forEach((l) => { const [p, n] = l.split(':'); for (let k = -win; k <= win; k++) usedLoc.add(`${p}:${+n + k}`); }); } }
// junk in root
const junk = fs.readdirSync(root).filter((n) => /^&|^\.!|\.bak|\.orig$|\.tmp$|~$|^Untitled|\.log$/.test(n) || (/\.html$/.test(n) && n !== 'index.html'));
// sizes
const lines = (f) => text.get(f).split('\n').length;
const byDir = {}; for (const f of files) { const d = path.dirname(rel(f)); byDir[d] = byDir[d] || [0, 0]; byDir[d][0]++; byDir[d][1] += lines(f); }
const big = [...files].sort((a, b) => lines(b) - lines(a)).slice(0, 15);
const todo = files.reduce((n, f) => n + (text.get(f).match(/\b(TODO|FIXME|HACK|XXX)\b/g) || []).length, 0);
const total = files.reduce((n, f) => n + lines(f), 0);
let o = `# Untangle report — ${path.basename(root)}\n\n${files.length} files · ${total} lines · ${sccs.length} import cycles · ${deadFiles.length} files nothing imports · ${deadExports.length} unused exports · ${dups.length} duplicated blocks · ${junk.length} junk files in root · ${todo} TODO/FIXME\n\n`;
o += `## Biggest files\n${big.map((f) => `- ${rel(f)} — ${lines(f)} lines, imported by ${importedBy.get(f)}`).join('\n')}\n\n`;
o += `## Folders\n${Object.entries(byDir).sort((a, b) => b[1][1] - a[1][1]).slice(0, 15).map(([d, [n, l]]) => `- ${d}: ${n} files, ${l} lines`).join('\n')}\n\n`;
o += `## Import cycles\n${sccs.length ? sccs.map((c) => '- ' + c.map(rel).join(' ⇄ ')).join('\n') : '- none'}\n\n`;
o += `## Files nothing imports (check before deleting: dynamic imports, scripts)\n${deadFiles.length ? deadFiles.map((f) => '- ' + rel(f)).join('\n') : '- none'}\n\n`;
o += `## Exports nothing else uses (may be safe to un-export or delete)\n${deadExports.slice(0, 80).map((x) => '- ' + x).join('\n') || '- none'}${deadExports.length > 80 ? `\n- …and ${deadExports.length - 80} more` : ''}\n\n`;
o += `## Duplicated blocks (8+ identical lines)\n${dups.slice(0, 40).map((l) => '- ' + l.join(' = ')).join('\n') || '- none'}\n\n`;
o += `## Junk in the project root (list only; delete with the owner's OK)\n${junk.map((j) => '- ' + j).join('\n') || '- none'}\n`;
process.stdout.write(o);
if (outFile) fs.writeFileSync(path.resolve(outFile), o);
