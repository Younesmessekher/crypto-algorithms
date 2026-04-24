def execute(text, mode):
    key = input("Clé (mot, ex: LEMON) : ").upper()
    res = ""
    key_index = 0
    for char in text.upper():
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - 65
            if mode == 'd':
                shift = -shift
            res += chr((ord(char) - 65 + shift) % 26 + 65)
            key_index += 1
        else:
            res += char
    return res