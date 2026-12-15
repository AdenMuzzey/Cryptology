import EncryptDes

def decryptDes(message, key, rounds=4):
    """Decrypt a 12-bit block encrypted with one to four toy DES rounds."""
    EncryptDes._validate_parameters(message, key, rounds)
    r, l = message // 64, message % 64
    for round_index in range(rounds - 1, -1, -1):
        bit = EncryptDes._round_subkey(key, round_index)
        # Reverse the round order while applying the same Feistel function.
        l, r = r, EncryptDes.f(r, bit) ^ l
    return r * 64 + l

if __name__ == "__main__":
    # print (f(23, 164)) # should be 4
    test = EncryptDes.des(475, 77)
    print (decryptDes(test, 77))