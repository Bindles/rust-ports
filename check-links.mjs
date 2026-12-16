// Check every internal link and asset reference in public/.
// Run from the site folder: bun check-links.mjs
import { readdir, readFile, stat } from "node:fs/promises";
import { extname, join, resolve } from "node:path";

const root = resolve("public");
const pages = [];

async function walk(dir) {
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) await walk(path);
    else if (extname(entry.name) === ".html") pages.push(path);
  }
}

async function exists(path) {
  try {
    await stat(path);
    return true;
  } catch {
    return false;
  }
}

await walk(root);
let bad = 0;

for (const page of pages) {
  const html = await readFile(page, "utf8");
  const refs = [...html.matchAll(/<[a-zA-Z][^>]*?\s(?:href|src)="([^"]+)"/g)].map((m) => m[1]);
  for (const ref of refs) {
    if (/^(https?:|mailto:|#|data:)/.test(ref)) continue;
    const clean = ref.split("#")[0].split("?")[0];
    if (!clean) continue;
    const target = clean.startsWith("/")
      ? join(root, clean)
      : resolve(join(page, ".."), clean);
    const candidates = [target, join(target, "index.html"), `${target}.html`];
    let ok = false;
    for (const candidate of candidates) ok ||= await exists(candidate);
    if (!ok) {
      bad++;
      console.log(`missing: ${page.slice(root.length)} -> ${ref}`);
    }
  }
}

console.log(bad === 0 ? `ok: ${pages.length} pages, no broken internal links` : `${bad} broken links`);
process.exit(bad === 0 ? 0 : 1);
