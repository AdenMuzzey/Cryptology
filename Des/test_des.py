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


if __name__ == "__main__":
    unittest.main()
