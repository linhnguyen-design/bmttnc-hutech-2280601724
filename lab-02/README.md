# Lab 02 - Classical Cipher

## Cài đặt và chạy

Mở terminal tại thư mục `lab-02`:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\\Scripts\\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Cài thư viện và chạy ứng dụng:

```bash
pip install -r requirements.txt
python app.py
```

Mở trình duyệt tại `http://127.0.0.1:5000`.

## API

Các endpoint đều nhận JSON qua `POST`:

- Caesar: `/api/caesar/encrypt`, `/api/caesar/decrypt`
- Vigenère: `/api/vigenere/encrypt`, `/api/vigenere/decrypt`
- Playfair: `/api/playfair/encrypt`, `/api/playfair/decrypt`, `/api/playfair/matrix`
- Transposition: `/api/transposition/encrypt`, `/api/transposition/decrypt`
- Rail Fence: `/api/railfence/encrypt`, `/api/railfence/decrypt`

Ví dụ mã hóa Caesar:

```json
{"plain_text":"Hello World","key":3}
```

Ví dụ giải mã Caesar:

```json
{"cipher_text":"Khoor Zruog","key":3}
```

Với Caesar, Transposition và Rail Fence, `key` là số. Với Vigenère và Playfair, `key` là chuỗi chữ. Playfair gộp J thành I và chỉ xử lý chữ cái A-Z.
