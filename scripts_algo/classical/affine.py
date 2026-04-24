def execute(text, mode):
    a = int(input("Coefficient a (doit être premier avec 26, ex: 5) : "))
    b = int(input("Décalage b (ex: 8) : "))
    res = ""
    if mode == 'd':
        # Trouver l'inverse de a mod 26
        for i in range(26):
            if (a * i) % 26 == 1:
                a_inv = i
                break
        a, b = a_inv, -b * a_inv
    for char in text.upper():
        if char.isalpha():
            x = ord(char) - 65
            res += chr(((a * x + b) % 26) + 65)
        else:
            res += char
    return res