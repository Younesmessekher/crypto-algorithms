from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
import os

def execute(text, mode):
    key_str = input("Clé (24 caractères pour 3DES) : ")
    key = key_str.encode('utf-8').ljust(24, b'\0')[:24]
    iv = os.urandom(8)
    cipher = Cipher(algorithms.TripleDES(key), modes.CBC(iv), backend=default_backend())
    padder = padding.PKCS7(64).padder()
    unpadder = padding.PKCS7(64).unpadder()
    
    if mode == 'e':
        encryptor = cipher.encryptor()
        padded_data = padder.update(text.encode('utf-8')) + padder.finalize()
        ciphertext = encryptor.update(padded_data) + encryptor.finalize()
        return (iv + ciphertext).hex()
    else:
        data = bytes.fromhex(text)
        iv, ciphertext = data[:8], data[8:]
        cipher = Cipher(algorithms.TripleDES(key), modes.CBC(iv), backend=default_backend())
        decryptor = cipher.decryptor()
        padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()
        plaintext = unpadder.update(padded_plaintext) + unpadder.finalize()
        return plaintext.decode('utf-8')