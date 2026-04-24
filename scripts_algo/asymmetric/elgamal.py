import random
import math
import os

def is_prime(n, k=5):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False
    r, s = 0, n - 1
    while s % 2 == 0:
        r += 1
        s //= 2
    for _ in range(k):
        a = random.randint(2, n - 2)
        x = pow(a, s, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def generate_prime(bits=256):
    while True:
        p = random.getrandbits(bits) | 1  # Ensure odd
        if is_prime(p):
            return p

def find_generator(p):
    for g in range(2, p):
        if pow(g, (p-1)//2, p) != 1 and pow(g, p-1, p) == 1:
            return g

def mod_inverse(a, m):
    m0, y, x = m, 0, 1
    if m == 1:
        return 0
    while a > 1:
        q = a // m
        m, a = a % m, m
        y, x = x - q * y, y
    if x < 0:
        x += m0
    return x

def generate_keys():
    p = generate_prime(256)
    g = find_generator(p)
    x = random.randint(1, p-2)
    y = pow(g, x, p)
    return p, g, x, y

def execute(text, mode):
    if mode == 'e':
        p, g, x, y = generate_keys()
        # Save keys
        with open('elgamal_keys.txt', 'w') as f:
            f.write(f"{p}\n{g}\n{x}\n{y}\n")
        k = random.randint(1, p-2)
        c1 = pow(g, k, p)
        m = int.from_bytes(text.encode('utf-8'), 'big')
        c2 = (m * pow(y, k, p)) % p
        return f"{c1},{c2}"
    else:
        if not os.path.exists('elgamal_keys.txt'):
            print("Clés non trouvées. Chiffrez d'abord.")
            return ""
        with open('elgamal_keys.txt', 'r') as f:
            lines = f.readlines()
            p = int(lines[0].strip())
            g = int(lines[1].strip())
            x = int(lines[2].strip())
            y = int(lines[3].strip())
        c1, c2 = map(int, text.split(','))
        s = pow(c1, x, p)
        s_inv = mod_inverse(s, p)
        m = (c2 * s_inv) % p
        try:
            plaintext = m.to_bytes((m.bit_length() + 7) // 8, 'big').decode('utf-8')
            return plaintext
        except:
            return str(m)