def decrypt_vigenere(ciphertext, key):
    """Decrypt ciphertext using the supplied Vigenere key."""
    if not key:
        raise ValueError("key must contain at least one ASCII letter")

    key_shifts = []
    for char in key:
        upper_char = char.upper()
        if len(upper_char) != 1 or not "A" <= upper_char <= "Z":
            raise ValueError("key must contain only ASCII letters")
        key_shifts.append(ord(upper_char) - ord("A"))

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

        shift = key_shifts[key_index % len(key_shifts)]
        decrypted_text.append(chr((ord(char) - base - shift) % 26 + base))
        key_index += 1

    return "".join(decrypted_text)
