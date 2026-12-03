import hashlib
import json
import time

class Block:
    def __init__(
        self,
        index,
        transactions,
        proof,
        previous_hash,
        timestamp=None
    ):
        self.index = index
        self.timestamp = timestamp if timestamp is not None else time.time()
        self.transactions = transactions
        self.proof = proof
        self.previous_hash = previous_hash

    def to_dict(self):
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "proof": self.proof,
            "previous_hash": self.previous_hash
        }

    def compute_hash(self):
        # Chuyển thông tin block thành JSON
        block_string = json.dumps(
            self.to_dict(),
            sort_keys=True,
            ensure_ascii=False
        ).encode("utf-8")

        # Tính SHA-256
        return hashlib.sha256(block_string).hexdigest()

    def __str__(self):
        return json.dumps(
            self.to_dict(),
            indent=4,
            ensure_ascii=False
        )
