def execute(text, mode):
    key = int(input("Décalage (ex: 3) : "))
    res = ""
    shift = key if mode == 'e' else -key
    for char in text.upper():
        if char.isalpha():
            res += chr((ord(char) - 65 + shift) % 26 + 65)
        else: res += char
    return res