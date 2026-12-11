// Local preview: bun serve.mjs, then open http://127.0.0.1:8099
const root = new URL("./public/", import.meta.url);
const types = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".svg": "image/svg+xml",
  ".js": "text/javascript; charset=utf-8",
};

Bun.serve({
  hostname: "127.0.0.1",
  port: 8099,
  async fetch(request) {
    const path = decodeURIComponent(new URL(request.url).pathname);
    const file = Bun.file(new URL(`.${path === "/" ? "/index.html" : path}`, root));
    if (!(await file.exists())) {
      const fallback = Bun.file(new URL(`.${path}/index.html`, root));
      if (await fallback.exists()) return new Response(fallback, { headers: { "content-type": "text/html; charset=utf-8" } });
      return new Response("not found", { status: 404 });
    }
    const ext = path.slice(path.lastIndexOf("."));
    return new Response(file, { headers: { "content-type": types[ext] ?? "application/octet-stream" } });
  },
});

console.log("http://127.0.0.1:8099");
