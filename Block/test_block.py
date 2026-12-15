from pathlib import Path
import sys
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from Block.DecodeBlock import hill_cipher_decode
from Block.EncodeBlock import hill_cipher_encode


class HillCipherTests(unittest.TestCase):
    def setUp(self):
        self.key_matrix = [[3, 3], [2, 5]]

    def test_encrypts_known_plaintext(self):
        self.assertEqual(hill_cipher_encode("HELP", self.key_matrix), "HIAT")

    def test_decrypts_known_ciphertext(self):
        self.assertEqual(hill_cipher_decode("HIAT", self.key_matrix), "HELP")

    def test_encrypt_decrypt_round_trip_with_padding_and_spaces(self):
        ciphertext = hill_cipher_encode("HE L", self.key_matrix)

        self.assertEqual(len(ciphertext) % len(self.key_matrix), 0)
        self.assertEqual(hill_cipher_decode(ciphertext, self.key_matrix), "HELX")


if __name__ == "__main__":
    unittest.main()
