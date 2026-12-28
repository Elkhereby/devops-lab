from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            status = 200
            body = b"Hello from my DevOps app!\n"
        elif self.path == "/health":
            status = 200
            body = b"OK\n"
        elif self.path == "/version":
            status = 200
            body = b"1.0.0\n"
        else:
            status = 404
            body = b"Not found\n"

        self.send_response(status)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


server = HTTPServer(("127.0.0.1", 8000), Handler)
print("App running at http://127.0.0.1:8000")
server.serve_forever()
