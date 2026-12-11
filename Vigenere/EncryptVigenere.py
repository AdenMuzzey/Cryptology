

def vigenere_encrypt(plaintext, key):
    """
    Encrypts the given plaintext using the Vigenère cipher with the provided key.

    :param plaintext: The text to be encrypted.
    :param key: The encryption key.
    :return: The encrypted ciphertext.
    """
    ciphertext = []
    key_length = len(key)
    key_index = 0

    for char in plaintext:
        if char.isalpha():
            shift = ord(key[key_index % key_length].lower()) - ord('a')
            if char.islower():
                encrypted_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            else:
                encrypted_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            ciphertext.append(encrypted_char)
            key_index += 1
        else:
            ciphertext.append(char)

    return ''.join(ciphertext)