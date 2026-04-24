def ksa(key):
    key_length = len(key)
    S = list(range(256))
    j = 0
    for i in range(256):
        j = (j + S[i] + key[i % key_length]) % 256
        S[i], S[j] = S[j], S[i]
    return S

def prga(S):
    i = 0
    j = 0
    while True:
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        K = S[(S[i] + S[j]) % 256]
        yield K

def execute(text, mode):
    key_str = input("Clé (chaîne de caractères) : ")
    key = [ord(c) for c in key_str]
    S = ksa(key)
    keystream = prga(S)
    res = ""
    for char in text:
        k = next(keystream)
        res += chr(ord(char) ^ k)
    return res