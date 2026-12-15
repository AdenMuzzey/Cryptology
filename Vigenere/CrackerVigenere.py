import helper
from CryptoMath.Frequency import chi_squared_score


import DecryptVigenere


ENGLISH_IC_THRESHOLD = 0.055


def _letter_values(text):
    """Return the numeric values of ASCII letters, skipping other characters."""
    values = []
    for char in text:
        if "A" <= char <= "Z":
            values.append(ord(char) - ord("A"))
        elif "a" <= char <= "z":
            values.append(ord(char) - ord("a"))
    return values


def _estimate_key_length(ciphertext, max_key_length):
    """Estimate the shortest Vigenère key period using index of coincidence."""
    if max_key_length < 1:
        raise ValueError("max_key_length must be at least 1")

    values = _letter_values(ciphertext)
    if len(values) < 2:
        raise ValueError("at least two ASCII letters are required to estimate the key")

    largest_candidate = min(max_key_length, len(values) // 2)
    for key_length in range(1, largest_candidate + 1):
        matching_pairs = 0
        total_pairs = 0
        for offset in range(key_length):
            counts = [0] * 26
            column_length = 0
            for value in values[offset::key_length]:
                counts[value] += 1
                column_length += 1

            matching_pairs += sum(count * (count - 1) for count in counts)
            total_pairs += column_length * (column_length - 1)

        if total_pairs and matching_pairs / total_pairs >= ENGLISH_IC_THRESHOLD:
            # Multiples of the true period also score highly, so prefer the shortest match.
            return key_length

    raise ValueError(
        "could not estimate a key length with English-like letter coincidence"
    )


def _estimate_key(ciphertext, key_length):
    """Choose one Caesar shift per key column using English frequencies."""
    values = _letter_values(ciphertext)
    frequencies = helper.frequency
    key_shifts = []

    for offset in range(key_length):
        column = values[offset::key_length]
        if not column:
            raise ValueError("key length exceeds the number of ciphertext letters")

        best_shift = 0
        best_score = float("inf")
        for shift in range(26):
            counts = [0] * 26
            for value in column:
                counts[(value - shift) % 26] += 1

            # The lowest chi-squared score best matches English letter counts.
            score = chi_squared_score(counts, frequencies)

            if score < best_score:
                best_score = score
                best_shift = shift

        key_shifts.append(best_shift)

    return "".join(chr(ord("A") + shift) for shift in key_shifts)


def crack_vigenere(ciphertext, max_key_length=20):
    """Return the most likely plaintext and key for a Vigenere ciphertext."""
    key_length = _estimate_key_length(ciphertext, max_key_length)
    key = _estimate_key(ciphertext, key_length)
    plaintext = DecryptVigenere.decrypt_vigenere(ciphertext, key)
    return plaintext, key
