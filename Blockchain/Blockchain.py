from datetime import datetime, timezone
import hashlib
import json


def _current_timestamp():
    """Return the current UTC time in an ISO-8601 representation."""
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _block_hash(block):
    """Hash the block's canonical JSON fields, excluding its own hash."""
    contents = {
        "index": block["index"],
        "timestamp": block["timestamp"],
        "data": block["data"],
        "previous_hash": block["previous_hash"],
    }
    encoded = json.dumps(
        contents, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def blockchain_start():
    """Create a chain containing a hashed genesis block."""
    genesis_block = {
        "index": 0,
        "timestamp": _current_timestamp(),
        "data": "Genesis Block",
        "previous_hash": "0",
    }
    # Hash only the block fields so the digest does not depend on itself.
    genesis_block["hash"] = _block_hash(genesis_block)
    return [genesis_block]


def blockchain_add_block(chain, data):
    """Append a block containing data and return the updated chain."""
    if not isinstance(chain, list):
        raise TypeError("chain must be a list of blocks")
    if not chain:
        raise ValueError("cannot add a block to an empty chain")

    previous_block = chain[-1]
    if not isinstance(previous_block, dict):
        raise ValueError("the last chain entry must be a block")
    previous_index = previous_block.get("index")
    previous_hash = previous_block.get("hash")
    if (
        not isinstance(previous_index, int)
        or isinstance(previous_index, bool)
        or previous_index < 0
        or not isinstance(previous_hash, str)
        or not previous_hash
    ):
        raise ValueError("the last block must have a valid index and hash")

    block = {
        "index": previous_index + 1,
        "timestamp": _current_timestamp(),
        "data": data,
        "previous_hash": previous_hash,
    }
    # Link the new block before hashing it to bind it to the current chain tip.
    block["hash"] = _block_hash(block)
    chain.append(block)
    return chain
