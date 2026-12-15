import helper
import affine
from CryptoMath.GCD import modInverse

def decryptAffine(word):
    """Decrypt text produced with the constants in the affine module."""
    plaintext = ''
    inverse = modInverse(affine.A, 36)
    for c in word:
        temp = helper.characters.index(c)
        # Undo the offset, then multiply by the modular inverse of A.
        plaintext += helper.characters[((temp - affine.B) * inverse) % 36]
    print(plaintext)
    return plaintext

if __name__ == "__main__":
    word = affine.affine("test.1234")
    decryptAffine(word)