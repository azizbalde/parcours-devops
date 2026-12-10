"""API minimaliste du projet fil rouge."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

ITEMS = [{"id": 1, "name": "premier item"}]


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, payload=None):
        body = b"" if payload is None else json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send(200, {"status": "ok", "uptime": "n/a"})
        elif self.path == "/version":
            self._send(200, {"version": "0.1.0"})
        elif self.path == "/items":
            self._send(200, ITEMS)
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self):
        if self.path == "/items":
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            item = {"id": len(ITEMS) + 1, "name": data.get("name", "")}
            ITEMS.append(item)
            self._send(201, item)
        else:
            self._send(404, {"error": "not found"})


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
