from pathlib import Path
import sys
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from CryptoMath.GCD import extended_gcd, gcd, modInverse
from CryptoMath.Factor import factor
from CryptoMath.EulerPhi import euler_phi
from CryptoMath.Frequency import chi_squared_score
from CryptoMath.MatrixModInverse import matrix_mod_inverse, matrix_vector_multiply_mod
from CryptoMath.Prime import is_prime, random_prime
from CryptoMath.Random import random_below


class GcdTests(unittest.TestCase):
    def test_gcd_returns_greatest_common_divisor(self):
        self.assertEqual(gcd(54, 24), 6)
        self.assertEqual(gcd(17, 5), 1)
        self.assertEqual(gcd(0, 9), 9)
        self.assertEqual(gcd(9, 0), 9)

    def test_gcd_returns_a_non_negative_result(self):
        self.assertEqual(gcd(-54, 24), 6)
        self.assertEqual(gcd(54, -24), 6)

    def test_extended_gcd_returns_gcd_and_bezout_coefficients(self):
        a, b = 240, 46
        result = extended_gcd(a, b)

        self.assertEqual(len(result), 3)
        common_divisor, x, y = result
        self.assertEqual(common_divisor, 2)
        self.assertEqual(a * x + b * y, common_divisor)

    def test_extended_gcd_handles_negative_inputs(self):
        a, b = -240, 46
        common_divisor, x, y = extended_gcd(a, b)

        self.assertEqual(common_divisor, 2)
        self.assertEqual(a * x + b * y, common_divisor)

    def test_mod_inverse_for_coprime_values(self):
        self.assertEqual(modInverse(3, 11), 4)
        self.assertEqual(modInverse(10, 17), 12)
        self.assertEqual(modInverse(-3, 11), 7)

    def test_mod_inverse_returns_minus_one_when_no_inverse_exists(self):
        self.assertEqual(modInverse(6, 9), -1)


class MatrixModInverseTests(unittest.TestCase):
    def test_matrix_vector_product_is_computed_modulo_n(self):
        self.assertEqual(
            matrix_vector_multiply_mod([[3, 3], [2, 5]], [7, 4], 26),
            [7, 8],
        )

    def test_returns_inverse_modulo_26(self):
        matrix = [[3, 3], [2, 5]]
        expected_inverse = [[15, 17], [20, 9]]

        self.assertEqual(matrix_mod_inverse(matrix, 26), expected_inverse)

        product = [
            [
                sum(matrix[row][k] * expected_inverse[k][column] for k in range(2))
                % 26
                for column in range(2)
            ]
            for row in range(2)
        ]
        self.assertEqual(product, [[1, 0], [0, 1]])

    def test_raises_when_matrix_is_not_invertible_modulo_n(self):
        with self.assertRaises(ValueError):
            matrix_mod_inverse([[2, 0], [0, 2]], 26)


class PrimeTests(unittest.TestCase):
    def test_is_prime_identifies_primes_and_composites(self):
        for prime in (2, 3, 5, 97):
            with self.subTest(value=prime):
                self.assertTrue(is_prime(prime))

        for composite in (0, 1, 4, 9, 15, 21):
            with self.subTest(value=composite):
                self.assertFalse(is_prime(composite))

    def test_random_prime_has_the_requested_bit_length(self):
        for bits in (2, 3, 8):
            with self.subTest(bits=bits):
                prime = random_prime(bits)
                self.assertGreaterEqual(prime, 1 << (bits - 1))
                self.assertLess(prime, 1 << bits)
                self.assertTrue(is_prime(prime))


class RandomTests(unittest.TestCase):
    def test_random_below_returns_value_in_requested_range(self):
        for _ in range(20):
            value = random_below(7)
            self.assertGreaterEqual(value, 0)
            self.assertLess(value, 7)

    def test_random_below_rejects_non_positive_bounds(self):
        with self.assertRaises(ValueError):
            random_below(0)


class FrequencyTests(unittest.TestCase):
    def test_chi_squared_score_is_zero_for_matching_frequencies(self):
        self.assertEqual(chi_squared_score([25, 25], [0.5, 0.5]), 0)

    def test_chi_squared_score_rejects_mismatched_inputs(self):
        with self.assertRaises(ValueError):
            chi_squared_score([10], [0.5, 0.5])


class EulerPhiTests(unittest.TestCase):
    def test_euler_phi_returns_totient_for_small_values(self):
        for number, expected in ((1, 1), (2, 1), (9, 6), (36, 12)):
            with self.subTest(number=number):
                self.assertEqual(euler_phi(number), expected)

    def test_euler_phi_rejects_non_positive_values(self):
        with self.assertRaises(ValueError):
            euler_phi(0)


class FactorizationTests(unittest.TestCase):
    def assert_is_nontrivial_factor(self, number, factor):
        self.assertIsNotNone(factor)
        self.assertGreater(factor, 1)
        self.assertLess(factor, number)
        self.assertEqual(number % factor, 0)

    def test_mode_1_uses_fermat(self):
        number = 5959
        self.assert_is_nontrivial_factor(number, factor(number, 1))

    def test_mode_2_uses_pollard_rho(self):
        number = 8051
        self.assert_is_nontrivial_factor(number, factor(number, 2))

    def test_mode_3_uses_pollard_p1(self):
        number = 1_010_707
        self.assert_is_nontrivial_factor(number, factor(number, 3))

    def test_mode_4_uses_quadratic_sieve(self):
        number = 11413
        self.assert_is_nontrivial_factor(number, factor(number, 4))

    def test_rejects_unknown_mode(self):
        with self.assertRaises(ValueError):
            factor(8051, 5)


if __name__ == "__main__":
    unittest.main()
