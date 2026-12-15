def _key_shifts(key):
    """Validate an ASCII-letter key and return its shifts in the range 0–25."""
    if not isinstance(key, str) or not key:
        raise ValueError("key must contain at least one ASCII letter")

    shifts = []
    for char in key:
        if "A" <= char <= "Z":
            shifts.append(ord(char) - ord("A"))
        elif "a" <= char <= "z":
            shifts.append(ord(char) - ord("a"))
        else:
            raise ValueError("key must contain only ASCII letters")
    return shifts
