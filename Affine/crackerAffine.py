from CryptoMath.GCD import gcd, modInverse
from CryptoMath.Frequency import chi_squared_score
import helper


def crack_affine(ciphertext):
    """Recover plaintext by testing valid Affine keys and scoring letter frequencies."""
    alphabet = helper.characters
    character_values = {char: index for index, char in enumerate(alphabet)}
    encoded_values = []

    for char in ciphertext:
        normalized = char.upper()
        if len(normalized) == 1 and normalized in character_values:
            encoded_values.append(character_values[normalized])

    if not encoded_values:
        raise ValueError("ciphertext must contain at least one letter or digit")

    best_key = None
    best_score = float("inf")
    for multiplier in range(len(alphabet)):
        if gcd(multiplier, len(alphabet)) != 1:
            continue

        inverse = modInverse(multiplier, len(alphabet))
        for offset in range(len(alphabet)):
            counts = [0] * len(helper.letters)
            for value in encoded_values:
                plain_value = (inverse * (value - offset)) % len(alphabet)
                if plain_value < len(helper.letters):
                    counts[plain_value] += 1

            letter_count = sum(counts)
            if not letter_count:
                continue

            # Normalize by sample count so ciphertext lengths remain comparable.
            score = chi_squared_score(counts, helper.frequency) / letter_count

            if score < best_score:
                best_score = score
                best_key = inverse, offset

    if best_key is None:
        raise ValueError("ciphertext does not contain enough letters to score")

    inverse, offset = best_key
    plaintext = []
    for char in ciphertext:
        normalized = char.upper()
        if len(normalized) == 1 and normalized in character_values:
            value = (inverse * (character_values[normalized] - offset)) % len(alphabet)
            decoded = alphabet[value]
            plaintext.append(decoded.lower() if char.islower() and decoded.isalpha() else decoded)
        else:
            plaintext.append(char)

    return "".join(plaintext)
