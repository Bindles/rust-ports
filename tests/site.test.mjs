// Every page must exist, have a title, the shared stylesheet and a footer.
import { expect, test } from "bun:test";
import { readdir, readFile } from "node:fs/promises";
import { extname, join, relative } from "node:path";

const publicDir = new URL("../public/", import.meta.url).pathname;
const rel = (path) => relative(publicDir, path).split("\\").join("/");

async function walk(dir) {
  const out = [];
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) out.push(...await walk(path));
    else if (extname(entry.name) === ".html") out.push(path);
  }
  return out.sort();
}

const files = await walk(publicDir);
const pages = files.map(rel);

test("the site has every expected page", () => {
  expect(pages.length).toBe(231);
  expect(pages).toContain("map.html");
  expect(pages).toContain("docs/index.html");
  expect(pages).toContain("blog/index.html");
});

for (const page of pages) {
  test(`${page} is a complete page`, async () => {
    const html = await readFile(join(publicDir, page), "utf8");
    expect(html).toContain("<title>");
    expect(html).toContain('href="/style.css"');
    expect(html).toContain('class="site-footer"');
    expect(html).toContain('href="/docs/"');
    expect(html).toContain('href="/map"');
  });
}

test("guides keep their table of contents", async () => {
  const guides = pages.filter((p) => p.startsWith("docs/") && p !== "docs/index.html");
  expect(guides.length).toBe(110);
  for (const page of guides) {
    const html = await readFile(join(publicDir, page), "utf8");
    expect(html).toContain("On this page:");
  }
});

test("the map links every guide and index links every post", async () => {
  const map = await readFile(join(publicDir, "map.html"), "utf8");
  const docsIndex = await readFile(join(publicDir, "docs/index.html"), "utf8");
  const blogIndex = await readFile(join(publicDir, "blog/index.html"), "utf8");
  const guides = pages.filter((p) => p.startsWith("docs/") && p !== "docs/index.html").map((p) => p.slice(5, -5));
  for (const slug of guides) {
    expect(map).toContain(`/docs/${slug}`);
    expect(docsIndex).toContain(`/docs/${slug}`);
  }
  const posts = pages.filter((p) => p.startsWith("blog/") && p !== "blog/index.html").map((p) => p.slice(5, -5));
  expect(posts.length).toBe(112);
  for (const slug of posts) expect(blogIndex).toContain(`/blog/${slug}`);
});

test("the unified catalog has one detailed record per port", async () => {
  const catalog = await readFile(join(publicDir, "catalog.html"), "utf8");
  expect((catalog.match(/<h3 id="/g) || []).length).toBe(111);
  expect(catalog).toContain('id="ironauth"');
  expect(catalog).toContain("Pending standalone repositories (34)");
  const guides = pages
    .filter((p) => p.startsWith("docs/") && p !== "docs/index.html")
    .map((p) => p.slice(5, -5));
  for (const slug of guides) expect(catalog).toContain(`id="${slug}"`);
});

test("pages stay static and self-contained", async () => {
  for (const page of pages) {
    const html = await readFile(join(publicDir, page), "utf8");
    expect(html).not.toContain("<script");
    expect(html).not.toMatch(/<(?:link|img|script)[^>]+(?:href|src)="http:/);
  }
});
