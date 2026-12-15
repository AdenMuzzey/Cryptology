
from _common import _key_shifts


def vigenere_encrypt(plaintext, key):
    """Encrypt ASCII letters with Vigenère, preserving case and punctuation."""
    ciphertext = []
    key_shifts = _key_shifts(key)
    key_index = 0

    for char in plaintext:
        if "A" <= char <= "Z":
            base = ord("A")
        elif "a" <= char <= "z":
            base = ord("a")
        else:
            ciphertext.append(char)
            continue

        # Advance the key only when an ASCII letter is encrypted.
        shift = key_shifts[key_index % len(key_shifts)]
        encrypted_char = chr((ord(char) - base + shift) % 26 + base)
        ciphertext.append(encrypted_char)
        key_index += 1

    return ''.join(ciphertext)