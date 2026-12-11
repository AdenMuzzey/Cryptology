import helper


if __package__:
    from . import DecryptVigenere
else:
    import DecryptVigenere


ENGLISH_IC_THRESHOLD = 0.055


def _letter_values(text):
    values = []
    for char in text:
        if "A" <= char <= "Z":
            values.append(ord(char) - ord("A"))
        elif "a" <= char <= "z":
            values.append(ord(char) - ord("a"))
    return values


def _estimate_key_length(ciphertext, max_key_length):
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
    values = _letter_values(ciphertext)
    frequencies = helper.frequency
    frequency_total = sum(frequencies)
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

            score = 0
            for letter, expected_frequency in enumerate(frequencies):
                expected_count = len(column) * expected_frequency / frequency_total
                score += (counts[letter] - expected_count) ** 2 / expected_count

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
