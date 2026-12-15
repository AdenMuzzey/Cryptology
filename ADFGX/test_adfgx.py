from pathlib import Path
import sys
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from ADFGX.DecryptADFGX import decrypt_adfgx
from ADFGX.EncryptADFGX import encrypt_adfgx


class AdfgxTests(unittest.TestCase):
    def test_encrypts_known_letters_to_adfgx_coordinates(self):
        self.assertEqual(encrypt_adfgx("AZ", "ZEBRAS"), "AXAA")

    def test_decrypts_known_adfgx_coordinates(self):
        self.assertEqual(decrypt_adfgx("AXAA", "ZEBRAS"), "AZ")

    def test_encrypt_decrypt_round_trip(self):
        plaintext = "ATTACK AT DAWN"
        key = "ZEBRAS"
        ciphertext = encrypt_adfgx(plaintext, key)

        self.assertEqual(decrypt_adfgx(ciphertext, key), "ATTACKATDAWN")

    def test_j_is_normalized_to_i(self):
        self.assertEqual(
            decrypt_adfgx(encrypt_adfgx("J", "KEY"), "KEY"),
            "I",
        )

    def test_rejects_malformed_coordinate_text(self):
        with self.assertRaises(ValueError):
            decrypt_adfgx("A", "KEY")
        with self.assertRaises(ValueError):
            decrypt_adfgx("AY", "KEY")


if __name__ == "__main__":
    unittest.main()
