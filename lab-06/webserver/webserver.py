from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit

HOST = "127.0.0.1"
PORT = 8080


class WebServerHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        # Chỉ lấy đường dẫn, bỏ query string
        path = urlsplit(self.path).path

        # Trình duyệt tự động yêu cầu favicon.ico
        if path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return

        if path == "/":
            content = """
            <!DOCTYPE html>
            <html lang="vi">
            <head>
                <meta charset="UTF-8">
                <title>My Web Server</title>
            </head>
            <body>
                <h1>Welcome to My Web Server</h1>
                <p>Day la trang chu.</p>
                <a href="/admin">Go to Admin</a>
            </body>
            </html>
            """

        elif path == "/admin":
            content = """
            <!DOCTYPE html>
            <html lang="vi">
            <head>
                <meta charset="UTF-8">
                <title>Admin</title>
            </head>
            <body>
                <h1>Admin Page</h1>
                <p>Day la trang quan tri.</p>
                <a href="/">Back to Home</a>
            </body>
            </html>
            """

        else:
            self.send_error(404, "Page Not Found")
            return

        encoded_content = content.encode("utf-8")

        try:
            self.send_response(200)
            self.send_header(
                "Content-Type",
                "text/html; charset=utf-8"
            )
            self.send_header(
                "Content-Length",
                str(len(encoded_content))
            )
            self.end_headers()

            self.wfile.write(encoded_content)

        except (BrokenPipeError, ConnectionResetError,
                ConnectionAbortedError):
            print("Client da ngat ket noi.")

    def log_message(self, format, *args):
        print(
            f"{self.client_address[0]} - {format % args}"
        )


def main():
    server = HTTPServer((HOST, PORT), WebServerHandler)

    print(f"Web Server dang chay tai http://{HOST}:{PORT}")
    print("Nhan Ctrl + C de dung server.")

    try:
        server.serve_forever()

    except KeyboardInterrupt:
        print("\nDang tat Web Server...")

    finally:
        server.server_close()


if __name__ == "__main__":
    main()
