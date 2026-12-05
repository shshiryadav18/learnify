"""Optional Python helper: create a local preview server for Learnify."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

HOST = "127.0.0.1"
PORT = 8000

print(f"Learnify preview: http://{HOST}:{PORT}")
print("Press Ctrl+C to stop the server.")
ThreadingHTTPServer((HOST, PORT), SimpleHTTPRequestHandler).serve_forever()
