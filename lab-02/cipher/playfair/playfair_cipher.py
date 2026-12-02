import re

class PlayfairCipher:
    def create_playfair_matrix(self, key=""):
        key = re.sub(r'[^A-Za-z]', '', key.upper()).replace('J', 'I')
        alphabet = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'
        sequence = []
        for char in key + alphabet:
            if char in alphabet and char not in sequence:
                sequence.append(char)
        return [sequence[i:i + 5] for i in range(0, 25, 5)]

    @staticmethod
    def _prepare(text):
        text = re.sub(r'[^A-Za-z]', '', text.upper()).replace('J', 'I')
        pairs, i = [], 0
        while i < len(text):
            first = text[i]
            if i + 1 >= len(text):
                second, i = 'X', i + 1
            elif text[i + 1] == first:
                second, i = 'X', i + 1
            else:
                second, i = text[i + 1], i + 2
            pairs.append(first + second)
        return pairs

    @staticmethod
    def _coords(matrix):
        return {char: (r, c) for r, row in enumerate(matrix) for c, char in enumerate(row)}

    def encrypt(self, plain_text, matrix):
        coords, output = self._coords(matrix), []
        for pair in self._prepare(plain_text):
            r1, c1 = coords[pair[0]]; r2, c2 = coords[pair[1]]
            if r1 == r2:
                output.extend((matrix[r1][(c1 + 1) % 5], matrix[r2][(c2 + 1) % 5]))
            elif c1 == c2:
                output.extend((matrix[(r1 + 1) % 5][c1], matrix[(r2 + 1) % 5][c2]))
            else:
                output.extend((matrix[r1][c2], matrix[r2][c1]))
        return ''.join(output)

    def decrypt(self, cipher_text, matrix):
        text = re.sub(r'[^A-Za-z]', '', cipher_text.upper()).replace('J', 'I')
        if len(text) % 2:
            raise ValueError('Bản mã Playfair phải có số ký tự chẵn.')
        coords, output = self._coords(matrix), []
        for i in range(0, len(text), 2):
            a, b = text[i], text[i + 1]
            r1, c1 = coords[a]; r2, c2 = coords[b]
            if r1 == r2:
                output.extend((matrix[r1][(c1 - 1) % 5], matrix[r2][(c2 - 1) % 5]))
            elif c1 == c2:
                output.extend((matrix[(r1 - 1) % 5][c1], matrix[(r2 - 1) % 5][c2]))
            else:
                output.extend((matrix[r1][c2], matrix[r2][c1]))
        return ''.join(output)

    # Backwards-compatible method name used in some lab instructions.
    def Playfair_encrypt(self, plain_text, matrix):
        return self.encrypt(plain_text, matrix)
