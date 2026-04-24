from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
import os

def execute(text, mode):
    key_str = input("Clé (16, 24 ou 32 caractères pour AES-128/192/256) : ")
    key = key_str.encode('utf-8').ljust(32, b'\0')[:32]  # Pad or truncate to 32 bytes
    iv = os.urandom(16)
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    padder = padding.PKCS7(128).padder()
    unpadder = padding.PKCS7(128).unpadder()
    
    if mode == 'e':
        encryptor = cipher.encryptor()
        padded_data = padder.update(text.encode('utf-8')) + padder.finalize()
        ciphertext = encryptor.update(padded_data) + encryptor.finalize()
        return (iv + ciphertext).hex()
    else:
        data = bytes.fromhex(text)
        iv, ciphertext = data[:16], data[16:]
        cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
        decryptor = cipher.decryptor()
        padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()
        plaintext = unpadder.update(padded_plaintext) + unpadder.finalize()
        return plaintext.decode('utf-8')