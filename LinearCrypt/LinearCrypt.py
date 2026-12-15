from collections.abc import Sequence

from Des.EncryptDes import f


_BLOCK_SIZE = 1 << 12
_HALF_MASK = (1 << 6) - 1
_PLAINTEXT_MASK = 0x001
_THREE_ROUND_STATE_MASK = 0x28C


def _parity(value: int) -> int:
    """Return one for odd population count, otherwise zero."""
    return value.bit_count() & 1


def linear_cryptanalysis(
    plaintexts: Sequence[int], ciphertexts: Sequence[int]
) -> list[tuple[int, int]]:
    """Rank the final-round subkeys for the repository's four-round toy DES.

    The attack uses the approximation
    parity(P & 0x001) == parity(S3 & 0x28C), where S3 is the state after
    three rounds. For each final-round subkey guess, it partially decrypts
    one round and ranks the guess by the absolute bias of that approximation.
    Results contain (subkey, matching_sample_count), in descending bias order.
    """
    if len(plaintexts) != len(ciphertexts) or not plaintexts:
        raise ValueError("provide equally sized, non-empty plaintexts and ciphertexts")

    observations = []
    for plaintext, ciphertext in zip(plaintexts, ciphertexts):
        if any(
            not isinstance(value, int) or not 0 <= value < _BLOCK_SIZE
            for value in (plaintext, ciphertext)
        ):
            raise ValueError("plaintexts and ciphertexts must be 12-bit integers")

        left, right = ciphertext >> 6, ciphertext & _HALF_MASK
        observations.append((plaintext, left, right))

    ranked_candidates = []
    sample_count = len(observations)
    for subkey in range(1 << 8):
        matches = 0
        for plaintext, left, right in observations:
            # Undo the final Feistel round for each guessed subkey.
            left_before_last_round = right ^ f(left, subkey)
            state_before_last_round = (left_before_last_round << 6) | left
            matches += (
                _parity(plaintext & _PLAINTEXT_MASK)
                == _parity(state_before_last_round & _THREE_ROUND_STATE_MASK)
            )

        bias = abs(matches - sample_count / 2)
        ranked_candidates.append((subkey, matches, bias))

    ranked_candidates.sort(key=lambda candidate: (-candidate[2], candidate[0]))
    return [(subkey, matches) for subkey, matches, _ in ranked_candidates]