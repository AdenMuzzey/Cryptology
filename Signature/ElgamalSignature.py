from CryptoMath.GCD import gcd, modInverse

from Signature._common import (
    _message_digest,
    _random_below,
    _safe_prime_group,
)


def elgamal_signature(message):
    """Return an ElGamal signature packet for a message.

    A fresh educational-size key is generated for each call.
    """
    modulus, subgroup_order, generator, _ = _safe_prime_group()
    private_key = _random_below(modulus - 2) + 1
    public_key = pow(generator, private_key, modulus)
    message_hash = _message_digest(message) % (modulus - 1)

    while True:
        nonce = _random_below(modulus - 2) + 1
        if gcd(nonce, modulus - 1) != 1:
            continue
        r = pow(generator, nonce, modulus)
        nonce_inverse = modInverse(nonce, modulus - 1)
        # Solve nonce*s ≡ H(message)-private_key*r (mod p-1).
        s = (nonce_inverse * (message_hash - private_key * r)) % (modulus - 1)
        if s != 0:
            break

    return {
        "algorithm": "ElGamal",
        "message": message,
        "signature": (r, s),
        "public_key": {
            "p": modulus,
            "g": generator,
            "y": public_key,
        },
    }


def verify_elgamal_signature(packet):
    """Verify an ElGamal signature packet; return False for invalid packets."""
    if not isinstance(packet, dict) or packet.get("algorithm") != "ElGamal":
        return False

    public_key = packet.get("public_key")
    signature = packet.get("signature")
    if (
        not isinstance(public_key, dict)
        or not isinstance(signature, (tuple, list))
        or len(signature) != 2
        or any(not isinstance(value, int) or isinstance(value, bool) for value in signature)
    ):
        return False

    modulus = public_key.get("p")
    generator = public_key.get("g")
    public_value = public_key.get("y")
    if any(
        not isinstance(value, int) or isinstance(value, bool)
        for value in (modulus, generator, public_value)
    ):
        return False
    r, s = signature
    if (
        modulus <= 2
        or not 1 < generator < modulus
        or not 1 <= public_value < modulus
        or not 1 <= r < modulus
        or not 1 <= s < modulus - 1
    ):
        return False
    try:
        message_hash = _message_digest(packet.get("message")) % (modulus - 1)
    except (TypeError, ValueError):
        return False
    # ElGamal verification checks the signature equation in the group mod p.
    return pow(generator, message_hash, modulus) == (
        pow(public_value, r, modulus) * pow(r, s, modulus)
    ) % modulus