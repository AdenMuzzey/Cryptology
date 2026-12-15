from CryptoMath.MatrixModInverse import (matrix_mod_inverse, matrix_vector_multiply_mod)

def hill_cipher_decode(encoded_text, key_matrix):
    """Decode Hill-cipher text using the inverse key matrix modulo 26."""
    #convert the encoded text to uppercase and remove spaces
    encoded_text = encoded_text.upper().replace(" ", "")

    #create a list to hold the decoded message
    decoded_message = []

    # The inverse matrix reverses the encryption transform.
    inverse_key_matrix = matrix_mod_inverse(key_matrix, 26)

    #loop through the encoded text in chunks of the key matrix size
    for i in range(0, len(encoded_text), len(key_matrix)):
        chunk = encoded_text[i:i + len(key_matrix)]
        #convert the chunk to a vector of numbers (A=0, B=1, ..., Z=25)
        vector = [ord(char) - ord('A') for char in chunk]

        decoded_vector = matrix_vector_multiply_mod(inverse_key_matrix, vector, 26)

        #convert the decoded vector back to characters and append to the decoded message
        decoded_message.extend([chr(num + ord('A')) for num in decoded_vector])

    #return the decoded message as a string
    return ''.join(decoded_message)