
import helper


def f(r, k):
    """Apply the toy DES expansion, key XOR, and pair of substitution boxes."""
    b = format(r, '06b')
    # This expansion feeds the two four-bit S-box inputs.
    expanded = int(b[0])*128 + int(b[1])*64 + int(b[3])*32 + int(b[2])*16 + int(b[3])*8 + int(b[2])*4 + int(b[4])*2 + int(b[5])
    result = expanded ^ k
    return helper.S1[result // 16] * 8 + helper.S2[result % 16]


def _round_subkey(key, round_index):
    """Return one eight-bit round key from the repository's toy key schedule."""
    expanded_key = key + (key * 512)
    return expanded_key // (2 ** (10 - round_index)) % 256


def _validate_parameters(message, key, rounds):
    """Validate a 12-bit block, an 8-bit key, and the supported round count."""
    for value, name, maximum in (
        (message, "message", 4095),
        (key, "key", 255),
        (rounds, "rounds", 4),
    ):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("{} must be an integer".format(name))
        minimum = 1 if name == "rounds" else 0
        if not minimum <= value <= maximum:
            if name == "rounds":
                raise ValueError("rounds must be an integer from 1 to 4")
            raise ValueError("{} is outside the supported range".format(name))


def des(message, key, rounds=4):
    """Encrypt a 12-bit block with one to four Feistel rounds."""
    _validate_parameters(message, key, rounds)

    l, r = message // 64, message % 64
    for round_index in range(rounds):
        bit = _round_subkey(key, round_index)
        # A Feistel round swaps halves and XORs the round function into the left half.
        l, r = r, f(r, bit) ^ l
    return l * 64 + r

if __name__ == "__main__":
    # print (f(23, 164)) # should be 4
    print (des(475, 77))