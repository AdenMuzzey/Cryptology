# Demonstration Blockchain

## Theory

A blockchain is an ordered sequence of blocks in which each block stores the hash of the preceding block. A block's hash is computed from its contents, including its position, timestamp, data, and previous-block hash. Changing a block changes its hash, which breaks the link stored by the next block and makes edits detectable when the expected chain head is trusted.

The first block is the genesis block. It has no preceding block, so this implementation uses the string `"0"` as its previous hash. Each later block increments the index and points to the hash of the current final block.

## This implementation

Block fields are serialized as canonical JSON (sorted keys and compact separators) and hashed with SHA-256. Timestamps are UTC. `blockchain_add_block` appends to and returns the same list that was passed in.

This is a teaching model, not a distributed blockchain: it has no peer network, consensus protocol, proof of work, or full-chain validation. A hash link alone does not prevent someone who can rewrite the whole list from recomputing its hashes.

## Files and tests

- `Blockchain.py` — genesis creation, hashing, and block appending
- `test_blockchain.py` — tests for genesis fields, links, and invalid input

Run the test file from the repository root using the general test command in the top-level README.
