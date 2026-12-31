"""Run Vachan on a laptop:  python dev_server.py   then open http://localhost:8000"""
import os
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from api.index import handler as Api

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'web')


class H(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, '.js': 'text/javascript', '.mjs': 'text/javascript', '.webp': 'image/webp', '.mp4': 'video/mp4'}

    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def do_GET(self):
        if self.path.startswith('/api/'):
            return Api.go(self)
        p = self.path.split('?')[0]
        if p != '/' and '.' not in p.rsplit('/', 1)[-1]:
            self.path = p + '.html'
        super().do_GET()

    def do_POST(self):
        Api.go(self)

    do_PUT = do_POST

    def end_headers(self):
        if not self.path.startswith('/api/'):
            self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

    def log_message(self, *a):
        pass


if __name__ == '__main__':
    port = int(sys.argv[1] if len(sys.argv) > 1 else os.environ.get('PORT', 8000))
    print('Vachan is running: http://localhost:%d' % port)
    ThreadingHTTPServer(('', port), H).serve_forever()
