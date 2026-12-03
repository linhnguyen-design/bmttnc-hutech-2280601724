from blockchain import Blockchain

def main():
    blockchain = Blockchain()

    # Thêm các giao dịch
    blockchain.add_transaction("Alice", "Bob", 10)
    blockchain.add_transaction("Bob", "Charlie", 5)
    blockchain.add_transaction("Charlie", "Alice", 3)

    # Đào block mới
    blockchain.mine_block("Miner")

    # Hiển thị toàn bộ blockchain
    for block in blockchain.chain:
        print(f"\nBlock #{block.index}")
        print(block)

        print("Hash:", block.compute_hash())

    # Kiểm tra tính hợp lệ
    print(
        "\nIs Blockchain Valid:",
        blockchain.is_chain_valid()
    )


if __name__ == "__main__":
    main()
