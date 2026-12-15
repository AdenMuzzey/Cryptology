from pathlib import Path
import sys
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from Des.EncryptDes import des
from DifferentialCrypt.DifferentailCrypt import differential_cryptanalysis


class DifferentialCryptanalysisTests(unittest.TestCase):
    def test_recovers_third_round_subkey_from_chosen_pairs(self):
        master_key = 77
        key_schedule = master_key + master_key * 512
        expected_subkey = key_schedule // (2 ** 8) % 256
        plaintext_pairs = []
        ciphertext_pairs = []

        for left_difference in (1, 4, 8, 7):
            for left in range(0, 64, 16):
                other_left = left ^ left_difference
                if left >= other_left:
                    continue
                for right in range(0, 64, 16):
                    plaintext_pair = (
                        (left << 6) | right,
                        (other_left << 6) | right,
                    )
                    ciphertext_pair = tuple(
                        des(plaintext, master_key, rounds=3)
                        for plaintext in plaintext_pair
                    )
                    plaintext_pairs.append(plaintext_pair)
                    ciphertext_pairs.append(ciphertext_pair)

        ranked_candidates = differential_cryptanalysis(
            plaintext_pairs, ciphertext_pairs
        )

        self.assertEqual(ranked_candidates[0], (expected_subkey, len(plaintext_pairs)))
        self.assertGreater(ranked_candidates[0][1], ranked_candidates[1][1])

    def test_requires_paired_plaintexts_to_share_r1(self):
        with self.assertRaises(ValueError):
            differential_cryptanalysis([(0, 1)], [(0, 0)])


if __name__ == "__main__":
    unittest.main()
