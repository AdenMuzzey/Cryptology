from pathlib import Path
import sys
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from Des.EncryptDes import des

from LinearCrypt import linear_cryptanalysis


class LinearCryptanalysisTests(unittest.TestCase):
    def test_ranks_the_final_round_subkey_first(self):
        master_key = 77
        key_schedule = master_key + master_key * 512
        expected_subkey = (key_schedule >> 7) & 0xFF
        plaintexts = list(range(1 << 12))
        ciphertexts = [des(plaintext, master_key) for plaintext in plaintexts]

        ranked_candidates = linear_cryptanalysis(plaintexts, ciphertexts)

        self.assertEqual(ranked_candidates[0][0], expected_subkey)
        self.assertGreater(
            abs(ranked_candidates[0][1] - len(plaintexts) / 2),
            abs(ranked_candidates[1][1] - len(plaintexts) / 2),
        )

    def test_requires_equally_sized_non_empty_samples(self):
        with self.assertRaises(ValueError):
            linear_cryptanalysis([0], [])

    def test_rejects_values_outside_the_12_bit_block(self):
        with self.assertRaises(ValueError):
            linear_cryptanalysis([1 << 12], [0])


if __name__ == "__main__":
    unittest.main()
