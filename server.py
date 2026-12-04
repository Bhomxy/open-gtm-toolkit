"""Optional localhost-only Claude bridge. Do not expose to the internet."""
import json
import os
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler, HTTPServer
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

HOST = "127.0.0.1"
PORT = 8765
ORIGIN = f"http://{HOST}:{PORT}"
WEB = Path(__file__).resolve().parent / "web"


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def respond(self, status, data):
        raw = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def valid_host(self):
        return self.headers.get("Host") == f"{HOST}:{PORT}"

    def do_GET(self):
        if not self.valid_host():
            return self.respond(403, {"error": "Invalid host"})
        if self.path == "/api/status":
            return self.respond(200, {"configured": bool(os.getenv("ANTHROPIC_API_KEY") and os.getenv("CLAUDE_MODEL"))})
        return super().do_GET()

    def do_POST(self):
        if self.path != "/api/claude":
            return self.respond(404, {"error": "Unknown endpoint"})
        if not self.valid_host() or self.headers.get("Origin") != ORIGIN or self.headers.get_content_type() != "application/json":
            return self.respond(403, {"error": "Local same-origin JSON requests only"})
        key, model = os.getenv("ANTHROPIC_API_KEY"), os.getenv("CLAUDE_MODEL")
        if not key or not model:
            return self.respond(503, {"error": "Set ANTHROPIC_API_KEY and CLAUDE_MODEL"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 40000:
                raise ValueError()
            data = json.loads(self.rfile.read(length))
            prompt = data.get("prompt")
            if not isinstance(prompt, str) or not prompt.strip():
                raise ValueError()
        except (ValueError, AttributeError, UnicodeError):
            return self.respond(400, {"error": "Invalid prompt"})
        payload = {"model": model, "max_tokens": 1200, "messages": [{"role": "user", "content": prompt}]}
        req = Request("https://api.anthropic.com/v1/messages",
                      data=json.dumps(payload).encode(), method="POST",
                      headers={"Content-Type": "application/json", "x-api-key": key, "anthropic-version": "2023-06-01"})
        try:
            with urlopen(req, timeout=60) as response:
                body = json.load(response)
            text = "\n".join(b.get("text", "") for b in body.get("content", []) if b.get("type") == "text")
            if not text:
                return self.respond(502, {"error": "No text response from Claude"})
            return self.respond(200, {"text": text})
        except HTTPError as error:
            return self.respond(502, {"error": f"Claude API returned HTTP {error.code}; check model, billing and key"})
        except (URLError, TimeoutError, ValueError):
            return self.respond(502, {"error": "Claude request failed; check connectivity"})


if __name__ == "__main__":
    print(f"Open {ORIGIN}/suite.html (localhost only)")
    HTTPServer((HOST, PORT), partial(Handler, directory=str(WEB))).serve_forever()
