import http.server
import socketserver
import webbrowser
from pathlib import Path

PORT = 8000
WEB_DIR = Path(__file__).resolve().parent

class RequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_DIR), **kwargs)

if __name__ == '__main__':
    url = f'http://localhost:{PORT}/templates/index.html'
    print(f'Serving UI at {url}')
    webbrowser.open_new_tab(url)
    with socketserver.TCPServer(('', PORT), RequestHandler) as httpd:
        print(f'Opened HTTP server on port {PORT}. Press Ctrl+C to stop.')
        httpd.serve_forever()
