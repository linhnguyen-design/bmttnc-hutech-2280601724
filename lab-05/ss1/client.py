import socket
import ssl

HOST = "127.0.0.1"
PORT = 8443

CERT_FILE = "certificates/server-cert.crt"


def main():
    message = input("Nhập tin nhắn gửi đến server: ")

    # Tạo SSL context và xác thực chứng chỉ server
    context = ssl.create_default_context(
        cafile=CERT_FILE
    )

    try:
        with socket.create_connection((HOST, PORT)) as sock:
            with context.wrap_socket(
                sock,
                server_hostname="localhost"
            ) as secure_socket:

                print("Đã kết nối SSL thành công.")

                secure_socket.sendall(
                    message.encode("utf-8")
                )

                response = secure_socket.recv(4096)

                print(
                    "Phản hồi từ server:",
                    response.decode("utf-8")
                )

    except (OSError, ssl.SSLError) as error:
        print("Lỗi kết nối:", error)


if __name__ == "__main__":
    main()
