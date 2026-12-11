from pathlib import Path
import sys
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

import DecryptVigenere
import EncryptVigenere
import CrackerVigenere


class VigenereTests(unittest.TestCase):
    def test_encrypt_matches_known_result(self):
        self.assertEqual(
            EncryptVigenere.vigenere_encrypt("ATTACKATDAWN", "LEMON"),
            "LXFOPVEFRNHR",
        )

    def test_decrypt_matches_known_result(self):
        self.assertEqual(
            DecryptVigenere.decrypt_vigenere("LXFOPVEFRNHR", "LEMON"),
            "ATTACKATDAWN",
        )

    def test_bee_text_round_trips(self):
        bee_text_path = PROJECT_ROOT / "bee.txt"
        plaintext = bee_text_path.read_text(encoding="utf-8")
        key = "BARRY"

        ciphertext = EncryptVigenere.vigenere_encrypt(plaintext, key)

        recovered_plaintext, recovered_key = CrackerVigenere.crack_vigenere(
            ciphertext
        )

        self.assertEqual(recovered_plaintext, plaintext)
        self.assertEqual(recovered_key, key)


if __name__ == "__main__":
    unittest.main()
