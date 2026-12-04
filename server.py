"""Prototype hosting gate. Set APP_USER and APP_PASSWORD in Render secrets."""
import os, hmac, base64
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
USER = os.environ.get("APP_USER", "")
PASSWORD = os.environ.get("APP_PASSWORD", "")
if not USER or len(PASSWORD) < 24:
    raise SystemExit("Configure APP_USER and a unique APP_PASSWORD of at least 24 characters")
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/health":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok")
            return
        expected = "Basic " + base64.b64encode((USER + ":" + PASSWORD).encode()).decode()
        if not hmac.compare_digest(self.headers.get("Authorization", "").encode(), expected.encode()):
            self.send_response(401)
            self.send_header("WWW-Authenticate", 'Basic realm="MyMoneyTracker", charset="UTF-8"')
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            return
        if path not in ("/", "/index.html"):
            self.send_error(404)
            return
        data = Path(__file__).with_name("index.html").read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'")
        self.send_header("Permissions-Policy", "camera=(), microphone=(self), geolocation=()")
        self.end_headers()
        self.wfile.write(data)
    def log_message(self, *args):
        pass
ThreadingHTTPServer(("0.0.0.0", int(os.environ.get("PORT", "10000"))), Handler).serve_forever()
