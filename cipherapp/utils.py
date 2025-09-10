# cipherapp/utils.py

def atbash_cipher(text: str) -> str:
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    reversed_alphabet = alphabet[::-1]
    mapping = str.maketrans(alphabet + alphabet.lower(),
                            reversed_alphabet + reversed_alphabet.lower())
    return text.translate(mapping)


def caesar_cipher(text: str, shift: int = 3, decrypt: bool = False) -> str:
    if decrypt:
        shift = -shift
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result


def vigenere_cipher(text: str, key: str, decrypt: bool = False) -> str:
    result = []
    key = key.lower()
    key_len = len(key)
    key_index = 0

    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % key_len]) - ord('a')
            if decrypt:
                shift = -shift
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
            key_index += 1
        else:
            result.append(char)
    return "".join(result)
