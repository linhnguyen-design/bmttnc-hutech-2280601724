from PIL import Image

INPUT_IMAGE = "encoded_image.png"

def extract_message(image_path):
    image = Image.open(image_path).convert("RGB")

    bits = ""

    for pixel in image.get_flattened_data():
        for channel in pixel:
            bits += str(channel & 1)

    # Đọc 32 bit đầu tiên để lấy độ dài thông điệp
    if len(bits) < 32:
        raise ValueError("Ảnh không chứa dữ liệu hợp lệ")

    message_length = int(bits[:32], 2)

    required_bits = 32 + message_length * 8

    if required_bits > len(bits):
        raise ValueError("Dữ liệu trong ảnh không đầy đủ")

    message_bits = bits[32:required_bits]

    message_bytes = bytearray()

    for index in range(0, len(message_bits), 8):
        byte = message_bits[index:index + 8]
        message_bytes.append(int(byte, 2))

    return message_bytes.decode("utf-8")


if __name__ == "__main__":
    try:
        message = extract_message(INPUT_IMAGE)

        print("Thông điệp được giải mã:")
        print(message)

    except (OSError, ValueError, UnicodeDecodeError) as error:
        print("Không thể giải mã:", error)
