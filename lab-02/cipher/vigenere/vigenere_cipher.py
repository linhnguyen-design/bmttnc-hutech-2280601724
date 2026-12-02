class VigenereCipher:
    @staticmethod
    def _key_shifts(key):
        if not key or not key.isascii() or not key.isalpha():
            raise ValueError("Key phải gồm các chữ cái A-Z.")
        return [ord(c.upper()) - ord('A') for c in key]

    def vigenere_encrypt(self, plain_text, key):
        return self._transform(plain_text, self._key_shifts(key), 1)

    def vigenere_decrypt(self, cipher_text, key):
        return self._transform(cipher_text, self._key_shifts(key), -1)

    @staticmethod
    def _transform(text, shifts, direction):
        result, index = [], 0
        for char in text:
            if char.isascii() and char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                shift = shifts[index % len(shifts)] * direction
                result.append(chr((ord(char) - base + shift) % 26 + base))
                index += 1
            else:
                result.append(char)
        return ''.join(result)
