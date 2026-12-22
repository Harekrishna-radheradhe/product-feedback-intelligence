"""Local dashboard server. Run: python app.py"""
import argparse
import json
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from model import analyse, parse_csv, validate
ROOT = Path(__file__).resolve().parent

class Handler(BaseHTTPRequestHandler):
    def send(self, content, mime, status=200):
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(content)

    def json(self, data, status=200):
        self.send(json.dumps(data, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8", status)

    def do_GET(self):
        if self.path == "/":
            self.send((ROOT/"index.html").read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/api/sample":
            self.json(analyse(parse_csv((ROOT/"sample_reviews.csv").read_text(encoding="utf-8"))))
        elif self.path == "/api/validation":
            self.json(validate())
        else:
            self.json({"error": "Not found"}, 404)

    def do_POST(self):
        if self.path != "/api/analyze":
            return self.json({"error": "Not found"}, 404)
        # Reject cross-origin requests to this local server.
        origin = self.headers.get("Origin")
        if origin and origin != "http://" + self.headers.get("Host", ""):
            return self.json({"error": "Origin not allowed"}, 403)
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 3_000_000:
                raise ValueError("File is empty or too large (3 MB limit).")
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict) or not isinstance(data.get("csv"), str):
                raise ValueError("Expected CSV text.")
            self.json(analyse(parse_csv(data["csv"])))
        except (ValueError, TypeError, UnicodeError, RecursionError) as e:
            self.json({"error": str(e)}, 400)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()
    try:
        server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    except OSError:
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    url = f"http://127.0.0.1:{server.server_port}"
    print(f"Product Feedback Intelligence is running at {url}", flush=True)
    print("Keep this window open. Press Ctrl+C to stop.", flush=True)
    if not args.no_browser:
        threading.Timer(.4, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()

if __name__ == "__main__":
    main()
