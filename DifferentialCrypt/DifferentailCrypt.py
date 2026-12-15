from Des.EncryptDes import f


def differential_cryptanalysis(plaintext_pairs, ciphertext_pairs):
    """Rank 8-bit third-round subkeys using chosen pairs for the 3-round cipher.

    Each plaintext is a 12-bit state packed as (L1 << 6) | R1. Paired
    plaintexts must have the same R1. Each ciphertext is the corresponding
    packed output after three Feistel rounds. Results are (subkey, match_count)
    pairs, ordered from most to fewest matching differentials.
    """
    if len(plaintext_pairs) != len(ciphertext_pairs) or not plaintext_pairs:
        raise ValueError(
            "provide equally sized, non-empty plaintext and ciphertext pairs"
        )

    observations = []
    for plaintext_pair, ciphertext_pair in zip(plaintext_pairs, ciphertext_pairs):
        if len(plaintext_pair) != 2 or len(ciphertext_pair) != 2:
            raise ValueError("each plaintext and ciphertext pair must contain two values")

        p1, p2 = plaintext_pair
        c1, c2 = ciphertext_pair
        if any(
            not isinstance(value, int) or not 0 <= value < 4096
            for value in (p1, p2, c1, c2)
        ):
            raise ValueError("plaintexts and ciphertexts must be 12-bit integers")

        l1, r1 = p1 >> 6, p1 & 0x3F
        other_l1, other_r1 = p2 >> 6, p2 & 0x3F
        if r1 != other_r1:
            raise ValueError("paired plaintexts must have the same R1 half")

        l4, r4 = c1 >> 6, c1 & 0x3F
        other_l4, other_r4 = c2 >> 6, c2 & 0x3F
        # With equal input right halves, the prior left-half difference is l1 ^ other_l1.
        expected_f_difference = (r4 ^ other_r4) ^ (l1 ^ other_l1)
        observations.append((l4, other_l4, expected_f_difference))

    round_function_outputs = [
        [f(right_half, subkey) for right_half in range(64)]
        for subkey in range(256)
    ]

    ranked_candidates = []
    for subkey in range(256):
        # Compare each guessed final-round function output with the observed difference.
        outputs = round_function_outputs[subkey]
        matches = sum(
            (outputs[l4] ^ outputs[other_l4]) == expected_difference
            for l4, other_l4, expected_difference in observations
        )
        ranked_candidates.append((subkey, matches))

    return sorted(
        ranked_candidates, key=lambda candidate: (-candidate[1], candidate[0])
    )
