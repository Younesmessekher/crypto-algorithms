def execute(text, mode):
    sub = input("Alphabet de substitution (26 lettres uniques, ex: QWERTYUIOPASDFGHJKLZXCVBNM) : ").upper()
    if len(sub) != 26 or len(set(sub)) != 26:
        raise ValueError("Doit contenir exactement 26 lettres uniques")
    alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if mode == 'e':
        mapping = {alpha[i]: sub[i] for i in range(26)}
    else:
        mapping = {sub[i]: alpha[i] for i in range(26)}
    res = ""
    for char in text.upper():
        if char.isalpha():
            res += mapping.get(char, char)
        else:
            res += char
    return res