// Every page must exist, have a title, the shared stylesheet and a footer.
import { expect, test } from "bun:test";
import { readFile } from "node:fs/promises";

const pages = [
  "/",
  "/active-job",
  "/toggles",
  "/inbound-email",
  "/fictory",
  "/blog/",
  "/blog/rust-ports-launch",
  "/blog/why-rust-ports",
  "/blog/sidekiq-wire-format",
  "/blog/flags-without-a-service",
  "/blog/webhook-to-inbox",
  "/blog/go-auth-port",
  "/docs/",
  "/docs/active-job",
  "/docs/toggles",
  "/docs/inbound-email",
  "/docs/fictory",
];

const fileFor = (page) =>
  new URL(
    `../public${page.endsWith("/") ? `${page}index.html` : `${page}.html`}`,
    import.meta.url,
  );

for (const page of pages) {
  test(`${page} is a complete page`, async () => {
    const html = await readFile(fileFor(page), "utf8");

    expect(html).toContain("<title>");
    expect(html).toContain('href="/style.css"');
    expect(html).toContain('class="site-footer"');
    expect(html).toContain('href="/docs/"');
  });
}

test("the guides keep their table of contents", async () => {
  for (const page of ["/docs/active-job", "/docs/toggles", "/docs/inbound-email", "/docs/fictory"]) {
    const html = await readFile(fileFor(page), "utf8");
    expect(html).toContain("On this page:");
  }
});
