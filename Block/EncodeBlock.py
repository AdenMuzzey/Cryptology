
from CryptoMath.MatrixModInverse import matrix_vector_multiply_mod


def hill_cipher_encode(plaintext, key_matrix):
    """Encode uppercase text in matrix-sized blocks using the Hill cipher."""
    #convert the plaintext to uppercase and remove spaces
    plaintext = plaintext.upper().replace(" ", "")

    #pad the plaintext with 'X' if its length is not a multiple of the key matrix size
    while len(plaintext) % len(key_matrix) != 0:
        plaintext += 'X'

    #create a list to hold the encoded message
    encoded_message = []

    #loop through the plaintext in chunks of the key matrix size
    for i in range(0, len(plaintext), len(key_matrix)):
        chunk = plaintext[i:i + len(key_matrix)]
        #convert the chunk to a vector of numbers (A=0, B=1, ..., Z=25)
        vector = [ord(char) - ord('A') for char in chunk]

        # Shared modular multiplication keeps encryption aligned with decryption.
        encoded_vector = matrix_vector_multiply_mod(key_matrix, vector, 26)

        #convert the encoded vector back to characters and append to the encoded message
        encoded_message.extend([chr(num + ord('A')) for num in encoded_vector])

    #return the encoded message as a string
    return ''.join(encoded_message)