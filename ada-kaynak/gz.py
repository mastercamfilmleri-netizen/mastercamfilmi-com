# GitHub Pages gibi gzip veren yerel sunucu
import http.server,gzip,os,io
class H(http.server.SimpleHTTPRequestHandler):
  protocol_version='HTTP/1.1'
  def log_message(s,*a):pass
  def do_GET(s):
    p=s.translate_path(s.path)
    if os.path.isdir(p):p=os.path.join(p,'index.html')
    if not os.path.isfile(p):return s.send_error(404)
    b=open(p,'rb').read();t=s.guess_type(p);z=t.startswith('text') or 'javascript' in t or 'xml' in t
    if z:b=gzip.compress(b,6)
    s.send_response(200);s.send_header('Content-Type',t+('; charset=utf-8' if t.startswith('text') else ''));s.send_header('Cache-Control','max-age=600')
    if z:s.send_header('Content-Encoding','gzip')
    s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
http.server.ThreadingHTTPServer(('',8123),lambda *a:H(*a,directory='/tmp/claude-0/s/583914717325/scratchpad/ada-son')).serve_forever()
