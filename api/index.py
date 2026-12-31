"""Vercel runs this file. dev_server.py uses the same handler on a laptop."""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vachan.app import handle  # noqa: E402


class handler(BaseHTTPRequestHandler):
    def go(self):
        size = int(self.headers.get('Content-Length') or 0)
        body = self.rfile.read(min(size, 4_400_000)) if size else b''
        ip = (self.headers.get('x-forwarded-for') or self.client_address[0]).split(',')[0].strip()
        try:
            code, out = handle(self.command, self.path, body, ip)
        except Exception as e:
            print('vachan error', type(e).__name__, e)
            code, out = 500, {'error': 'Something went wrong here. Try again.'}
        raw = json.dumps(out, ensure_ascii=False).encode()
        self.send_response(code)
        for k, v in (('Content-Type', 'application/json; charset=utf-8'), ('Cache-Control', 'no-store'),
                     ('X-Content-Type-Options', 'nosniff'), ('Referrer-Policy', 'no-referrer'), ('Content-Length', str(len(raw)))):
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(raw)

    do_GET = do_POST = do_PUT = go
