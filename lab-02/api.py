from flask import Flask, jsonify, request, render_template
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.playfair import PlayfairCipher
from cipher.transposition import TranspositionCipher
from cipher.railfence import RailFenceCipher

app = Flask(__name__, template_folder='templates')
caesar = CaesarCipher()
vigenere = VigenereCipher()
playfair = PlayfairCipher()
transposition = TranspositionCipher()
railfence = RailFenceCipher()

@app.get('/')
def home():
    return render_template('index.html')

@app.get('/api/health')
def health():
    return jsonify({'status': 'ok', 'message': 'Lab 02 Cipher API is running'})

def payload():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        raise ValueError('Vui lòng gửi dữ liệu JSON hợp lệ.')
    return data

def text_value(data, name):
    value = data.get(name, '')
    if not isinstance(value, str):
        raise ValueError(f'{name} phải là chuỗi.')
    return value

def key_value(data, default=None):
    value = data.get('key', default)
    if value is None:
        if default is not None:
            return default
        raise ValueError('Key không được để trống.')
    if str(value).strip() == '' and default is None:
        raise ValueError('Key không được để trống.')
    return value

def api_call(fn):
    try:
        data = payload()
        return jsonify(fn(data))
    except (ValueError, TypeError, KeyError) as exc:
        return jsonify({'error': str(exc)}), 400

@app.post('/api/caesar/encrypt')
def caesar_encrypt():
    return api_call(lambda d: {'encrypted_text': caesar.encrypt_text(text_value(d, 'plain_text'), int(key_value(d)))})

@app.post('/api/caesar/decrypt')
def caesar_decrypt():
    return api_call(lambda d: {'decrypted_text': caesar.decrypt_text(text_value(d, 'cipher_text'), int(key_value(d)))})

@app.post('/api/vigenere/encrypt')
def vigenere_encrypt():
    return api_call(lambda d: {'encrypted_text': vigenere.vigenere_encrypt(text_value(d, 'plain_text'), str(key_value(d)))})

@app.post('/api/vigenere/decrypt')
def vigenere_decrypt():
    return api_call(lambda d: {'decrypted_text': vigenere.vigenere_decrypt(text_value(d, 'cipher_text'), str(key_value(d)))})

@app.post('/api/playfair/matrix')
@app.post('/api/playfair/creatematrix')
def playfair_matrix():
    return api_call(lambda d: {'playfair_matrix': playfair.create_playfair_matrix(text_value(d, 'key'))})

@app.post('/api/playfair/encrypt')
def playfair_encrypt():
    def run(d):
        matrix = playfair.create_playfair_matrix(str(key_value(d, '')))
        return {'encrypted_text': playfair.encrypt(text_value(d, 'plain_text'), matrix), 'playfair_matrix': matrix}
    return api_call(run)

@app.post('/api/playfair/decrypt')
def playfair_decrypt():
    def run(d):
        matrix = playfair.create_playfair_matrix(str(key_value(d, '')))
        return {'decrypted_text': playfair.decrypt(text_value(d, 'cipher_text'), matrix), 'playfair_matrix': matrix}
    return api_call(run)

@app.post('/api/transposition/encrypt')
def transposition_encrypt():
    return api_call(lambda d: {'encrypted_text': transposition.encrypt(text_value(d, 'plain_text'), int(key_value(d)))})

@app.post('/api/transposition/decrypt')
def transposition_decrypt():
    return api_call(lambda d: {'decrypted_text': transposition.decrypt(text_value(d, 'cipher_text'), int(key_value(d)))})

@app.post('/api/railfence/encrypt')
def railfence_encrypt():
    return api_call(lambda d: {'encrypted_text': railfence.rail_fence_encrypt(text_value(d, 'plain_text'), int(key_value(d)))})

@app.post('/api/railfence/decrypt')
def railfence_decrypt():
    return api_call(lambda d: {'decrypted_text': railfence.rail_fence_decrypt(text_value(d, 'cipher_text'), int(key_value(d)))})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
