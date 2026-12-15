from EncryptADFGX import create_adfgx_square

def decrypt_adfgx(ciphertext, key):
    """Decode ADFGX coordinate pairs using the keyed 5-by-5 square."""
    if len(ciphertext) % 2:
        raise ValueError("ciphertext must contain coordinate pairs")

    adfgx_square = create_adfgx_square(key)
    inverse_square = {coordinates: letter for letter, coordinates in adfgx_square.items()}
    decrypted_message = []
    for i in range(0, len(ciphertext), 2):
        coordinates = (ciphertext[i], ciphertext[i + 1])
        if coordinates not in inverse_square:
            raise ValueError("ciphertext contains an invalid ADFGX coordinate")
        # Each coordinate pair maps directly back through the inverse square.
        decrypted_message.append(inverse_square[coordinates])
    return ''.join(decrypted_message)