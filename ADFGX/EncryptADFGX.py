
def encrypt_adfgx(plaintext, key):
    """Encode letters as coordinates in the keyed 5-by-5 ADFGX square."""
    adfgx_square = create_adfgx_square(key)

    plaintext = plaintext.replace(" ", "").upper().replace("J", "I")
    encrypted_message = []
    for char in plaintext:
        if char in adfgx_square:
            row, col = adfgx_square[char]
            encrypted_message.append(row)
            encrypted_message.append(col)
    return ''.join(encrypted_message)


def create_adfgx_square(key):
    """Create a keyed ADFGX square, combining I and J in one cell."""
    key_letters = []
    for char in key.upper():
        if char.isalpha():
            normalized = "I" if char == "J" else char
            if normalized in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" and normalized not in key_letters:
                key_letters.append(normalized)

    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    remaining_letters = [char for char in alphabet if char not in key_letters]
    adfgx_square = {}
    ordered_letters = key_letters + remaining_letters
    for index, letter in enumerate(ordered_letters):
        adfgx_square[letter] = ("ADFGX"[index // 5], "ADFGX"[index % 5])
    return adfgx_square