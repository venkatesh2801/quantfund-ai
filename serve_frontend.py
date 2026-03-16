"""Simple HTTP server for frontend during development."""
import http.server
import socketserver
import os

PORT = 8001

web_dir = os.path.join(os.path.dirname(__file__), 'frontend')
os.chdir(web_dir)

Handler = http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serving frontend at http://localhost:{PORT}")
    httpd.serve_forever()