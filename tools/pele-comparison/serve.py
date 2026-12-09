"""Serve this folder on 127.0.0.1:8931; `compare.html?save=1` POSTs its results here and they are written to results.json."""
import http.server, pathlib
class H(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get('Content-Length', 0)))
        pathlib.Path('results.json').write_bytes(body)
        self.send_response(204); self.end_headers()
http.server.ThreadingHTTPServer(('127.0.0.1', 8931), H).serve_forever()
