import contextlib
import io
from pathlib import Path
import sys
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from Affine.crackerAffine import crack_affine
import affine
import decryptAffine
import helper


class AffineTests(unittest.TestCase):
    def test_affine_encrypts_alphanumeric_text(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            ciphertext = affine.affine("test.1234")

        self.assertEqual(ciphertext, "0XV049EJ")
        self.assertEqual(output.getvalue().strip(), ciphertext)

    def test_decrypt_affine_recovers_plaintext(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            plaintext = decryptAffine.decryptAffine("0XV049EJ")

        self.assertEqual(plaintext, "TEST1234")
        self.assertEqual(output.getvalue().strip(), "TEST1234")
        
    def test_crack_affine_recovers_plaintext(self):
        bee_text_path = PROJECT_ROOT / "bee.txt"
        plaintext = helper.stripperWithNumbers(
            bee_text_path.read_text(encoding="utf-8")
        ) + "1234"
        multiplier, offset = 7, 11
        ciphertext = "".join(
            helper.characters[
                (helper.characters.index(char) * multiplier + offset) % 36
            ]
            for char in plaintext
        )

        self.assertEqual(crack_affine(ciphertext), plaintext)


if __name__ == "__main__":
    unittest.main()
