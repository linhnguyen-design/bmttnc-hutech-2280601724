from block import Block

class Blockchain:
    def __init__(self):
        self.chain = []
        self.pending_transactions = []

        # Tạo khối Genesis
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis_block = Block(
            index=1,
            transactions=[],
            proof=1,
            previous_hash="0"
        )

        self.chain.append(genesis_block)

    def get_last_block(self):
        return self.chain[-1]

    def add_transaction(self, sender, receiver, amount):
        transaction = {
            "sender": sender,
            "receiver": receiver,
            "amount": amount
        }

        self.pending_transactions.append(transaction)

        return len(self.chain) + 1

    def proof_of_work(self, previous_proof):
        proof = 1

        while True:
            value = str(proof ** 2 - previous_proof ** 2).encode()

            import hashlib
            hash_operation = hashlib.sha256(value).hexdigest()

            if hash_operation[:4] == "0000":
                return proof

            proof += 1

    def mine_block(self, miner_address):
        previous_block = self.get_last_block()

        previous_proof = previous_block.proof

        proof = self.proof_of_work(previous_proof)

        # Thêm phần thưởng cho người đào
        self.pending_transactions.append({
            "sender": "Genesis",
            "receiver": miner_address,
            "amount": 1
        })

        previous_hash = previous_block.compute_hash()

        new_block = Block(
            index=len(self.chain) + 1,
            transactions=self.pending_transactions.copy(),
            proof=proof,
            previous_hash=previous_hash
        )

        self.chain.append(new_block)

        self.pending_transactions = []

        return new_block

    def is_chain_valid(self):
        for index in range(1, len(self.chain)):
            current_block = self.chain[index]
            previous_block = self.chain[index - 1]

            # Kiểm tra liên kết hash
            if current_block.previous_hash != previous_block.compute_hash():
                return False

            # Kiểm tra Proof of Work
            value = str(
                current_block.proof ** 2
                - previous_block.proof ** 2
            ).encode()

            import hashlib
            hash_operation = hashlib.sha256(value).hexdigest()

            if not hash_operation.startswith("0000"):
                return False

        return True
