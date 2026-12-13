/*
  Build the public site into ./dist — only the web pages and the files they use.
  Design folders (social-media/) and unused photos never reach the host.
*/
import { cp, mkdir, readdir, readFile, rm, stat } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { dirname, join, posix, extname } from 'node:path';

const root = process.cwd();
const out = join(root, 'dist');

const PAGES = ['index.html', 'about.html', 'journal.html', '404.html', 'article.html'];
// Files the pages load directly or through CSS.
const ALWAYS = ['assets/css/tailwind.css', 'assets/js/site.js'];

const refPattern = /(?:href|src|srcset|content)="([^"]*assets\/[^"]+)"|url\(\s*['"]?([^'")]*assets\/[^'")]+)['"]?\s*\)/g;

async function collectRefs(files) {
  const refs = new Set(ALWAYS);
  for (const file of files) {
    const text = await readFile(join(root, file), 'utf8');
    for (const match of text.matchAll(refPattern)) {
      const raw = (match[1] || match[2] || '').split(',')[0].trim();
      if (!raw || /^(https?:)?\/\//.test(raw)) continue;
      refs.add(raw.replace(/^\.?\//, '').split('?')[0].split('#')[0]);
    }
  }
  return [...refs];
}

const chosenPages = PAGES.filter((page) => existsSync(join(root, page)));
const refs = await collectRefs(chosenPages);

await rm(out, { recursive: true, force: true });
await mkdir(out, { recursive: true });

const copied = [];
const missing = [];

for (const page of chosenPages) {
  await cp(join(root, page), join(out, page));
  copied.push(page);
}

// One more pass: any asset a copied CSS/JS points to.
const queue = [...refs];
const seen = new Set();
while (queue.length) {
  const rel = queue.shift();
  if (seen.has(rel)) continue;
  seen.add(rel);
  if (!existsSync(join(root, rel))) {
    missing.push(rel);
    continue;
  }
  const target = join(out, rel);
  await mkdir(dirname(target), { recursive: true });
  await cp(join(root, rel), target);
  copied.push(rel);
  if (extname(rel) === '.css') {
    const text = await readFile(join(root, rel), 'utf8');
    for (const match of text.matchAll(refPattern)) {
      const raw = (match[1] || match[2] || '').trim();
      if (!raw || /^(https?:)?\/\//.test(raw)) continue;
      const resolved = posix.normalize(posix.join(posix.dirname(rel), raw.split('?')[0]));
      queue.push(resolved);
    }
  }
}

async function totalBytes(dir) {
  let sum = 0;
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) sum += await totalBytes(path);
    else sum += (await stat(path)).size;
  }
  return sum;
}

const size = await totalBytes(out);
console.log(`dist ready: ${copied.length} files, ${(size / 1024 / 1024).toFixed(2)} MB`);
if (missing.length) {
  console.log('Missing referenced files:');
  for (const file of missing) console.log(`  - ${file}`);
  process.exitCode = 1;
}
