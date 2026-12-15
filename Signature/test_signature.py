from pathlib import Path
import sys
import unittest
from unittest.mock import patch

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from Signature.RSASignature import RSA_signature, verify_RSA
from Signature.DSASignature import DSA_signature, verify_DSA_signature
from Signature.ElgamalSignature import elgamal_signature, verify_elgamal_signature


class RSASignatureTests(unittest.TestCase):
    @patch("Signature.RSASignature._random_prime", side_effect=(61, 53))
    def test_message_only_signature_packet_verifies(self, prime_mock):
        packet = RSA_signature("message")

        self.assertEqual(packet["message"], "message")
        self.assertEqual(set(packet["public_key"]), {"e", "n"})
        self.assertTrue(verify_RSA(packet))
        self.assertEqual(prime_mock.call_count, 2)

        tampered_packet = dict(packet, message="tampered")
        self.assertFalse(verify_RSA(tampered_packet))


class ElGamalSignatureTests(unittest.TestCase):
    @patch(
        "Signature.ElgamalSignature._safe_prime_group",
        return_value=(23, 11, 5, 4),
    )
    @patch("Signature.ElgamalSignature._random_below", side_effect=(6, 4))
    def test_message_only_signature_packet_verifies(self, random_mock, group_mock):
        packet = elgamal_signature(b"message")

        self.assertEqual(packet["message"], b"message")
        self.assertEqual(set(packet["public_key"]), {"p", "g", "y"})
        self.assertTrue(verify_elgamal_signature(packet))
        self.assertEqual(random_mock.call_count, 2)
        group_mock.assert_called_once_with()

        tampered_packet = dict(packet, message=b"tampered")
        self.assertFalse(verify_elgamal_signature(tampered_packet))


class DSASignatureTests(unittest.TestCase):
    @patch(
        "Signature.DSASignature._safe_prime_group",
        return_value=(23, 11, 5, 4),
    )
    @patch("Signature.DSASignature._random_below", side_effect=(2, 4))
    def test_message_only_signature_packet_verifies(self, random_mock, group_mock):
        packet = DSA_signature(b"message")

        self.assertEqual(packet["message"], b"message")
        self.assertEqual(set(packet["public_key"]), {"p", "q", "g", "y"})
        self.assertTrue(verify_DSA_signature(packet))
        self.assertEqual(random_mock.call_count, 2)
        group_mock.assert_called_once_with()

        tampered_packet = dict(packet, message=b"tampered")
        self.assertFalse(verify_DSA_signature(tampered_packet))


if __name__ == "__main__":
    unittest.main()
