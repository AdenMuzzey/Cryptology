from pathlib import Path
import sys
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from Blockchain import blockchain_add_block, blockchain_start


class BlockchainTests(unittest.TestCase):
    def test_start_creates_a_hashed_genesis_block(self):
        chain = blockchain_start()

        self.assertEqual(len(chain), 1)
        self.assertEqual(chain[0]["index"], 0)
        self.assertEqual(chain[0]["data"], "Genesis Block")
        self.assertEqual(chain[0]["previous_hash"], "0")
        self.assertEqual(len(chain[0]["hash"]), 64)
        self.assertTrue(chain[0]["timestamp"].endswith("Z"))

    def test_add_block_links_to_the_previous_block(self):
        chain = blockchain_start()
        genesis_hash = chain[0]["hash"]

        updated_chain = blockchain_add_block(chain, {"amount": 5})

        self.assertIs(updated_chain, chain)
        self.assertEqual(len(chain), 2)
        self.assertEqual(chain[1]["index"], 1)
        self.assertEqual(chain[1]["data"], {"amount": 5})
        self.assertEqual(chain[1]["previous_hash"], genesis_hash)
        self.assertEqual(len(chain[1]["hash"]), 64)

    def test_multiple_blocks_link_in_order(self):
        chain = blockchain_start()
        blockchain_add_block(chain, "first")
        blockchain_add_block(chain, "second")

        self.assertEqual([block["index"] for block in chain], [0, 1, 2])
        self.assertEqual(chain[2]["previous_hash"], chain[1]["hash"])

    def test_rejects_empty_chain(self):
        with self.assertRaises(ValueError):
            blockchain_add_block([], "data")

    def test_unserializable_data_does_not_change_chain(self):
        chain = blockchain_start()
        original_length = len(chain)

        with self.assertRaises(TypeError):
            blockchain_add_block(chain, object())

        self.assertEqual(len(chain), original_length)


if __name__ == "__main__":
    unittest.main()
