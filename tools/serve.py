#!/usr/bin/env python3
"""Локальный сервер как на Vercel: чистые адреса (/vrachi → vrachi.html) и 404.html для неизвестных путей."""
import http.server
import io
import os
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def send_head(self):
        path = urllib.parse.unquote(self.path.split("?", 1)[0].split("#", 1)[0])
        if path != "/" and not os.path.splitext(path)[1] and (ROOT / (path.strip("/") + ".html")).exists():
            self.path = "/" + path.strip("/") + ".html"
            path = self.path
        if path != "/" and not (ROOT / path.lstrip("/")).exists() and (ROOT / "404.html").exists():
            data = (ROOT / "404.html").read_bytes()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            return io.BytesIO(data)
        return super().send_head()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8090
    http.server.ThreadingHTTPServer(("", port), H).serve_forever()
