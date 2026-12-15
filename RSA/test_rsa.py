from pathlib import Path
import sys
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from DecryptRSA import decrypt
from EncryptRSA import encrypt, generate_keypair


class RSATests(unittest.TestCase):
    def test_key_generation_returns_inverse_exponents(self):
        public_key, private_key = generate_keypair(61, 53, 17)

        self.assertEqual(public_key, (17, 3233))
        self.assertEqual(private_key, (2753, 3233))

    def test_encrypt_decrypt_round_trip(self):
        public_key, private_key = generate_keypair(61, 53, 17)
        ciphertext = encrypt(65, public_key)

        self.assertEqual(ciphertext, 2790)
        self.assertEqual(decrypt(ciphertext, private_key), 65)

    def test_key_generation_rejects_non_prime_inputs(self):
        with self.assertRaises(ValueError):
            generate_keypair(15, 53, 17)

    def test_key_generation_rejects_non_coprime_public_exponent(self):
        with self.assertRaises(ValueError):
            generate_keypair(61, 53, 12)

    def test_encryption_rejects_message_outside_modulus(self):
        public_key, _ = generate_keypair(61, 53, 17)
        with self.assertRaises(ValueError):
            encrypt(3233, public_key)

    def test_decryption_rejects_ciphertext_outside_modulus(self):
        _, private_key = generate_keypair(61, 53, 17)
        with self.assertRaises(ValueError):
            decrypt(3233, private_key)


if __name__ == "__main__":
    unittest.main()
