import socket
import ssl

HOST = "127.0.0.1"
PORT = 8443

CERT_FILE = "certificates/server-cert.crt"
KEY_FILE = "certificates/server-key.key"


def main():
    # Tạo SSL context cho server
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)

    context.load_cert_chain(
        certfile=CERT_FILE,
        keyfile=KEY_FILE
    )

    server_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    server_socket.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    server_socket.bind((HOST, PORT))
    server_socket.listen(5)

    print(f"SSL Server đang chạy tại {HOST}:{PORT}")

    try:
        while True:
            client_socket, address = server_socket.accept()

            try:
                with context.wrap_socket(
                    client_socket,
                    server_side=True
                ) as secure_socket:

                    print("Client kết nối:", address)

                    data = secure_socket.recv(4096)

                    if data:
                        message = data.decode("utf-8")
                        print("Tin nhắn nhận được:", message)

                        response = "Server đã nhận: " + message
                        secure_socket.sendall(
                            response.encode("utf-8")
                        )

            except ssl.SSLError as error:
                print("Lỗi SSL:", error)

    except KeyboardInterrupt:
        print("\nĐang tắt server...")

    finally:
        server_socket.close()


if __name__ == "__main__":
    main()
