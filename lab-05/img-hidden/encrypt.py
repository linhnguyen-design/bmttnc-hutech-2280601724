from PIL import Image

INPUT_IMAGE = "image.jpg"
OUTPUT_IMAGE = "encoded_image.png"

def text_to_bits(message):
    data = message.encode("utf-8")

    # Thêm độ dài dữ liệu 4 byte ở đầu
    payload = len(data).to_bytes(4, "big") + data

    return "".join(
        format(byte, "08b")
        for byte in payload
    )


def hide_message(image_path, output_path, message):
    image = Image.open(image_path).convert("RGB")

    pixels = list(image.get_flattened_data())

    bits = text_to_bits(message)

    if len(bits) > len(pixels) * 3:
        raise ValueError("Thông điệp quá dài so với ảnh")

    new_pixels = []
    bit_index = 0

    for pixel in pixels:
        new_pixel = []

        for channel in pixel:
            if bit_index < len(bits):
                # Thay bit cuối cùng của kênh màu
                new_channel = (
                    (channel & 0b11111110)
                    | int(bits[bit_index])
                )

                bit_index += 1
            else:
                new_channel = channel

            new_pixel.append(new_channel)

        new_pixels.append(tuple(new_pixel))

    image.putdata(new_pixels)

    # Bắt buộc lưu PNG để tránh mất dữ liệu LSB
    image.save(output_path, format="PNG")

    print("Đã giấu thông điệp thành công.")
    print("Ảnh kết quả:", output_path)


if __name__ == "__main__":
    message = input("Nhập thông điệp cần giấu: ")

    try:
        hide_message(
            INPUT_IMAGE,
            OUTPUT_IMAGE,
            message
        )
    except (OSError, ValueError) as error:
        print("Lỗi:", error)
