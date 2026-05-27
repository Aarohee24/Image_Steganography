from Crypto.Cipher import AES
import base64

def decrypt_message(enc_data, key):
    data = base64.b64decode(enc_data)

    nonce = data[:16]
    tag = data[16:32]
    ciphertext = data[32:]

    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
    return cipher.decrypt_and_verify(ciphertext, tag).decode()