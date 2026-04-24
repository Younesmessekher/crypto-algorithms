import numpy as np

def mod_inverse(a, m):
    for i in range(m):
        if (a * i) % m == 1:
            return i
    return None

def matrix_inverse_mod26(matrix):
    det = int(np.round(np.linalg.det(matrix))) % 26
    det_inv = mod_inverse(det, 26)
    if det_inv is None:
        raise ValueError("Matrice non inversible")
    adj = np.round(np.linalg.inv(matrix) * det).astype(int) % 26
    return (adj * det_inv) % 26

def execute(text, mode):
    print("Entrez la matrice 2x2 (4 nombres séparés par espaces, ex: 6 24 1 13) : ")
    matrix = np.array([int(x) for x in input().split()]).reshape(2, 2)
    if mode == 'd':
        matrix = matrix_inverse_mod26(matrix)
    res = ""
    text = text.upper().replace(" ", "")
    if len(text) % 2 != 0:
        text += 'X'  # Padding
    for i in range(0, len(text), 2):
        pair = [ord(text[i]) - 65, ord(text[i+1]) - 65]
        result = np.dot(matrix, pair) % 26
        res += chr(result[0] + 65) + chr(result[1] + 65)
    return res