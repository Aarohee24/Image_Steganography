from Crypto.Cipher import AES
import base64

def encrypt_message(message, key):
    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(message.encode())

    # store nonce + tag + ciphertext
    return base64.b64encode(cipher.nonce + tag + ciphertext).decode()