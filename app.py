import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import redis


db = redis.Redis(
    host=os.environ.get("REDIS_HOST", "localhost"),
    port=6379,
    socket_connect_timeout=2,
    socket_timeout=2,
)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            if self.path == "/":
                visits = db.incr("visits")
                status = 200
                body = f"Page visits: {visits}\n".encode("utf-8")
            elif self.path == "/health":
                db.ping()
                status = 200
                body = b"OK\n"
            elif self.path == "/version":
                status = 200
                body = b"3.0.0\n"
            else:
                status = 404
                body = b"Not found\n"
        except redis.RedisError:
            status = 503
            body = b"Database unavailable\n"

        self.send_response(status)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


server = ThreadingHTTPServer(("0.0.0.0", 8000), Handler)
print("App listening on port 8000")
server.serve_forever()