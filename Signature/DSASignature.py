from CryptoMath.GCD import modInverse

from Signature._common import (
    _message_digest,
    _random_below,
    _safe_prime_group,
)


def DSA_signature(message):
    """Return a DSA signature packet for a message.

    A fresh educational-size key is generated for each call.
    """
    modulus, subgroup_order, _, generator = _safe_prime_group()
    private_key = _random_below(subgroup_order - 1) + 1
    public_key = pow(generator, private_key, modulus)
    message_hash = _message_digest(message) % subgroup_order

    while True:
        nonce = _random_below(subgroup_order - 1) + 1
        r = pow(generator, nonce, modulus) % subgroup_order
        if r == 0:
            continue
        nonce_inverse = modInverse(nonce, subgroup_order)
        # DSA computes s = k^-1(H(message) + x*r) modulo q.
        s = (nonce_inverse * (message_hash + private_key * r)) % subgroup_order
        if s != 0:
            break

    return {
        "algorithm": "DSA",
        "message": message,
        "signature": (r, s),
        "public_key": {
            "p": modulus,
            "q": subgroup_order,
            "g": generator,
            "y": public_key,
        },
    }


def verify_DSA_signature(packet):
    """Verify a DSA signature packet; return False for invalid packets."""
    if not isinstance(packet, dict) or packet.get("algorithm") != "DSA":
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
    subgroup_order = public_key.get("q")
    generator = public_key.get("g")
    public_value = public_key.get("y")
    if any(
        not isinstance(value, int) or isinstance(value, bool)
        for value in (modulus, subgroup_order, generator, public_value)
    ):
        return False
    r, s = signature
    if (
        modulus <= 2
        or not 1 < subgroup_order < modulus
        or not 1 < generator < modulus
        or not 1 <= public_value < modulus
        or not 1 <= r < subgroup_order
        or not 1 <= s < subgroup_order
    ):
        return False
    try:
        message_hash = _message_digest(packet.get("message")) % subgroup_order
    except (TypeError, ValueError):
        return False

    inverse_s = modInverse(s, subgroup_order)
    if inverse_s == -1:
        return False
    u1 = (message_hash * inverse_s) % subgroup_order
    u2 = (r * inverse_s) % subgroup_order
    # The recovered subgroup value must match the signature's r component.
    verified_r = (
        pow(generator, u1, modulus) * pow(public_value, u2, modulus) % modulus
    ) % subgroup_order
    return verified_r == r
    