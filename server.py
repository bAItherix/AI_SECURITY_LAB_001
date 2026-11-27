from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json, os
from urllib.parse import urlsplit
from pathlib import Path
from lab import run
from workbench import investigate
from tasks import public_tasks, check_answer

class Handler(BaseHTTPRequestHandler):
    def do_HEAD(self):
        if urlsplit(self.path).path == '/':
            self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.end_headers()
        else:
            self.send_error(404)
    def do_GET(self):
        if urlsplit(self.path).path == '/tasks':
            self.send_json(public_tasks()); return
        if urlsplit(self.path).path == '/':
            data=Path(__file__).with_name('index.html').read_bytes()
            self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.end_headers(); self.wfile.write(data)
        else:
            self.send_error(404)
    def send_json(self, value):
        data=json.dumps(value).encode()
        self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(data)
    def do_POST(self):
        if urlsplit(self.path).path not in ('/simulate','/answer','/workbench'):
            self.send_error(404); return
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=1024: raise ValueError()
            q=json.loads(self.rfile.read(n))
            if urlsplit(self.path).path == '/workbench':
                self.send_json(investigate(q['role'],q['fault'],q['enforce'],q['verify'])); return
            if urlsplit(self.path).path == '/answer':
                self.send_json(check_answer(q['id'],q['answer'])); return
            if q['case'] not in ('normal','timeout','unauthorized') or type(q['secure']) is not bool: raise ValueError()
            data=json.dumps(run(q['case'],q['secure'])).encode()
        except (ValueError,KeyError,TypeError):
            self.send_error(400); return
        self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(data)

if __name__=='__main__':
    ThreadingHTTPServer(('0.0.0.0',int(os.environ.get('PORT','8000'))),Handler).serve_forever()
