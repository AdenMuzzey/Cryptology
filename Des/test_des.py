import unittest

import DecryptDes
import EncryptDes


class DesTests(unittest.TestCase):
    def test_round_function_matches_known_result(self):
        self.assertEqual(EncryptDes.f(23, 164), 4)

    def test_decryption_recovers_message_after_encryption(self):
        for message, key in [(0, 0), (1, 255), (475, 77), (1024, 77), (4095, 128)]:
            with self.subTest(message=message, key=key):
                ciphertext = EncryptDes.des(message, key)
                self.assertEqual(DecryptDes.decryptDes(ciphertext, key), message)

    def test_decryption_recovers_each_supported_round_count(self):
        message, key = 475, 77
        for rounds in range(1, 5):
            with self.subTest(rounds=rounds):
                ciphertext = EncryptDes.des(message, key, rounds)
                self.assertEqual(
                    DecryptDes.decryptDes(ciphertext, key, rounds), message
                )

    def test_rejects_out_of_range_block_and_key_values(self):
        with self.assertRaises(ValueError):
            EncryptDes.des(4096, 77)
        with self.assertRaises(ValueError):
            DecryptDes.decryptDes(0, 256)


if __name__ == "__main__":
    unittest.main()
