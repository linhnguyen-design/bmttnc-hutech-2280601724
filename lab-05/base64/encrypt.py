import base64

def encrypt_base64(message):
    # Chuyển chuỗi thành bytes
    message_bytes = message.encode("utf-8")

    # Mã hóa Base64
    encoded_bytes = base64.b64encode(message_bytes)

    return encoded_bytes.decode("utf-8")


if __name__ == "__main__":
    message = input("Nhập thông tin cần mã hóa: ")

    encrypted_message = encrypt_base64(message)

    print("Thông tin sau khi mã hóa Base64:")
    print(encrypted_message)
