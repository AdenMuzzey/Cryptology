from _common import _key_shifts


def decrypt_vigenere(ciphertext, key):
    """Decrypt ASCII letters with Vigenère, preserving case and punctuation."""
    key_shifts = _key_shifts(key)

    decrypted_text = []
    key_index = 0
    for char in ciphertext:
        if "A" <= char <= "Z":
            base = ord("A")
        elif "a" <= char <= "z":
            base = ord("a")
        else:
            decrypted_text.append(char)
            continue

        # Keep key alignment identical to encryption by skipping nonletters.
        shift = key_shifts[key_index % len(key_shifts)]
        decrypted_text.append(chr((ord(char) - base - shift) % 26 + base))
        key_index += 1

    return "".join(decrypted_text)
