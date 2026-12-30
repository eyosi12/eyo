import { createServer } from "node:http";

export function createAppServer({ startedAt = Date.now() } = {}) {
  return createServer((req, res) => {
    res.setHeader("content-type", "application/json; charset=utf-8");
    if (req.method === "GET" && req.url === "/health") {
      res.writeHead(200);
      res.end(JSON.stringify({ status: "ok" }));
      return;
    }
    if (req.method === "GET" && req.url === "/ready") {
      res.writeHead(200);
      res.end(JSON.stringify({ ready: true, uptimeSeconds: Math.floor((Date.now() - startedAt) / 1000) }));
      return;
    }
    res.writeHead(404);
    res.end(JSON.stringify({ error: "not_found" }));
  });
}

if (process.argv[1] && new URL(import.meta.url).pathname === process.argv[1]) {
  const port = Number(process.env.PORT || 3000);
  createAppServer().listen(port, () => {
    console.log(`PulseAPI listening on port ${port}`);
  });
}
