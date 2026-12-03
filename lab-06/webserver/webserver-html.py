from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

HOST = "127.0.0.1"
PORT = 8080

BASE_DIR = Path(__file__).resolve().parent

class WebServerHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        routes = {
            "/": "index.html",
            "/admin": "admin.html"
        }

        filename = routes.get(self.path)

        if filename is None:
            self.send_error(404, "Page Not Found")
            return

        file_path = BASE_DIR / filename

        try:
            content = file_path.read_bytes()
        except OSError:
            self.send_error(500, "Cannot read HTML file")
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()

        self.wfile.write(content)


def main():
    server = HTTPServer((HOST, PORT), WebServerHandler)

    print(f"Web Server dang chay tai http://{HOST}:{PORT}")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nDang tat Web Server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
