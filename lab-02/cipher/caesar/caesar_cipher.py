from .alphabet import ALPHABET

class CaesarCipher:
    def __init__(self):
        self.alphabet = ALPHABET

    def encrypt_text(self, text: str, key: int) -> str:
        return self._transform(text, int(key))

    def decrypt_text(self, text: str, key: int) -> str:
        return self._transform(text, -int(key))

    def _transform(self, text: str, shift: int) -> str:
        result = []
        for char in text:
            if char.isascii() and char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                result.append(chr((ord(char) - base + shift) % 26 + base))
            else:
                result.append(char)
        return ''.join(result)
