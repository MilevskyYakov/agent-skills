#!/usr/bin/env python3
"""Serve only synthetic prototype fixtures on loopback; no writes or proxying."""
from __future__ import annotations

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def make_server(port=0, production=False):
    # Read all sources before binding; missing assets fail closed.
    logic = (ASSETS / "logic.html").read_bytes()
    ui = (ASSETS / "ui.html").read_text(encoding="utf-8")
    if production:
        ui = ui.replace('data-prototype="true"', 'data-prototype="false"', 1)
    routes = {"/": ui.encode(), "/bookings": ui.encode(), "/logic.html": logic}

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            content = routes.get(urlsplit(self.path).path)
            if content is None:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(content)

        def log_message(self, format, *args):
            pass

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--production", action="store_true", help="Exercise baseline-only fixture gate, not a deployment")
    args = parser.parse_args()
    server = make_server(args.port, args.production)
    print(f"Synthetic fixture: http://127.0.0.1:{server.server_port}/bookings?variant=A", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
