
def chi_squared_score(counts, expected_frequencies):
    """Score observed counts against expected relative frequencies."""
    if not counts or len(counts) != len(expected_frequencies):
        raise ValueError("counts and expected frequencies must be non-empty and equal-sized")
    if any(frequency <= 0 for frequency in expected_frequencies):
        raise ValueError("expected frequencies must all be positive")
    if any(count < 0 for count in counts):
        raise ValueError("observed counts cannot be negative")

    total_count = sum(counts)
    if total_count <= 0:
        raise ValueError("counts must have a positive total")
    frequency_total = sum(expected_frequencies)

    score = 0
    for count, frequency in zip(counts, expected_frequencies):
        expected_count = total_count * frequency / frequency_total
        # Normalize deviations by their expected count for the chi-squared statistic.
        score += (count - expected_count) ** 2 / expected_count
    return score


def char_frequency(string):
    """Return a count for each distinct character in the input string."""
    frequency = {}
    for char in string:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1
    return frequency