import unittest

from CryptoMath.GCD import extended_gcd, gcd, modInverse


class GcdTests(unittest.TestCase):
    def test_gcd_returns_greatest_common_divisor(self):
        self.assertEqual(gcd(54, 24), 6)
        self.assertEqual(gcd(17, 5), 1)
        self.assertEqual(gcd(0, 9), 9)
        self.assertEqual(gcd(9, 0), 9)

    def test_extended_gcd_returns_gcd_and_bezout_coefficients(self):
        # The four-value result is consumed by modInverse as (g, _, x, _).
        a, b = 240, 46
        result = extended_gcd(a, b)

        self.assertEqual(len(result), 3)
        common_divisor, x, y = extended_gcd(a, b)
        self.assertEqual(common_divisor, 2)
        self.assertEqual(a * x + b * y, common_divisor)

    def test_mod_inverse_for_coprime_values(self):
        self.assertEqual(modInverse(3, 11), 4)
        self.assertEqual(modInverse(10, 17), 12)

    def test_mod_inverse_returns_minus_one_when_no_inverse_exists(self):
        self.assertEqual(modInverse(6, 9), -1)


if __name__ == "__main__":
    unittest.main()
