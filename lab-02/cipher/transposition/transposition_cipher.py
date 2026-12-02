class TranspositionCipher:
    @staticmethod
    def _validate_key(key):
        key = int(key)
        if key < 1:
            raise ValueError('Key phải là số nguyên lớn hơn 0.')
        return key

    def encrypt(self, text, key):
        key = self._validate_key(key)
        return ''.join(text[col::key] for col in range(key))

    def decrypt(self, text, key):
        key = self._validate_key(key)
        length, rows = len(text), (len(text) + key - 1) // key
        short_cols = key * rows - length
        cols = [rows - 1 if col >= key - short_cols else rows for col in range(key)]
        result, pos = [''] * rows, 0
        for col, col_len in enumerate(cols):
            for row in range(col_len):
                result[row] += text[pos]; pos += 1
        return ''.join(result)
