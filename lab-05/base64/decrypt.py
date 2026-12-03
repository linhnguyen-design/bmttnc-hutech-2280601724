import base64

def decrypt_base64(encoded_message):
    try:
        # Chuyển chuỗi thành bytes
        encoded_bytes = encoded_message.encode("utf-8")

        # Giải mã Base64
        decoded_bytes = base64.b64decode(
            encoded_bytes,
            validate=True
        )

        return decoded_bytes.decode("utf-8")

    except (ValueError, UnicodeDecodeError) as error:
        raise ValueError("Dữ liệu Base64 không hợp lệ") from error


if __name__ == "__main__":
    encoded_message = input("Nhập chuỗi Base64 cần giải mã: ")

    try:
        decrypted_message = decrypt_base64(encoded_message)

        print("Thông tin sau khi giải mã:")
        print(decrypted_message)

    except ValueError as error:
        print("Lỗi:", error)
