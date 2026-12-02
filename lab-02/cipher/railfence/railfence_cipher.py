class RailFenceCipher:
    @staticmethod
    def _validate_rails(num_rails):
        num_rails = int(num_rails)
        if num_rails < 1:
            raise ValueError('Số rail phải lớn hơn 0.')
        return num_rails

    def rail_fence_encrypt(self, plain_text, num_rails):
        rails_count = self._validate_rails(num_rails)
        if rails_count == 1 or rails_count >= len(plain_text):
            return plain_text
        rails, rail, direction = [[] for _ in range(rails_count)], 0, 1
        for char in plain_text:
            rails[rail].append(char)
            if rail == 0: direction = 1
            elif rail == rails_count - 1: direction = -1
            rail += direction
        return ''.join(''.join(row) for row in rails)

    def rail_fence_decrypt(self, cipher_text, num_rails):
        rails_count = self._validate_rails(num_rails)
        if rails_count == 1 or rails_count >= len(cipher_text):
            return cipher_text
        pattern, rail, direction = [], 0, 1
        for _ in cipher_text:
            pattern.append(rail)
            if rail == 0: direction = 1
            elif rail == rails_count - 1: direction = -1
            rail += direction
        counts = [pattern.count(i) for i in range(rails_count)]
        rails, offset = [], 0
        for count in counts:
            rails.append(list(cipher_text[offset:offset + count])); offset += count
        positions = [0] * rails_count
        output = []
        for rail in pattern:
            output.append(rails[rail][positions[rail]])
            positions[rail] += 1
        return ''.join(output)
