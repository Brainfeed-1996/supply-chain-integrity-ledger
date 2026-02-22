import hashlib
import json
import time
import logging
import threading
from typing import List, Dict

# Industrial Logging
logging.basicConfig(level=logging.INFO, format='{"timestamp": "%(asctime)s", "level": "%(levelname)s", "message": "%(message)s"}')
logger = logging.getLogger("BlockchainLedger")

class Block:
    def __init__(self, index: int, transactions: List[Dict], timestamp: float, previous_hash: str, nonce: int = 0):
        self.index = index
        self.transactions = transactions
        self.timestamp = timestamp
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.compute_hash()

    def compute_hash(self) -> str:
        block_string = json.dumps(self.__dict__, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()

class SupplyChainLedger:
    """
    Industrial Blockchain for Supply Chain Integrity.
    Demonstrates: Proof of Work, Immutable Ledger, and Multi-threaded Mining.
    """
    def __init__(self, difficulty: int = 4):
        self.unconfirmed_transactions = []
        self.chain = []
        self.difficulty = difficulty
        self.lock = threading.Lock()
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis_block = Block(0, [], time.time(), "0")
        self.chain.append(genesis_block)
        logger.info("Genesis block created.")

    @property
    def last_block(self) -> Block:
        return self.chain[-1]

    def add_transaction(self, sender: str, receiver: str, item_id: str, status: str):
        transaction = {
            "sender": sender,
            "receiver": receiver,
            "item_id": item_id,
            "status": status,
            "timestamp": time.time()
        }
        with self.lock:
            self.unconfirmed_transactions.append(transaction)
            logger.info(f"Transaction added: {item_id} from {sender}")

    def proof_of_work(self, block: Block) -> str:
        block.nonce = 0
        computed_hash = block.compute_hash()
        while not computed_hash.startswith('0' * self.difficulty):
            block.nonce += 1
            computed_hash = block.compute_hash()
        return computed_hash

    def add_block(self, block: Block, proof: str) -> bool:
        previous_hash = self.last_block.hash
        if previous_hash != block.previous_hash:
            return False
        if not proof.startswith('0' * self.difficulty):
            return False
        
        block.hash = proof
        self.chain.append(block)
        return True

    def mine(self) -> int:
        if not self.unconfirmed_transactions:
            return -1

        last_block = self.last_block
        new_block = Block(index=last_block.index + 1,
                          transactions=self.unconfirmed_transactions,
                          timestamp=time.time(),
                          previous_hash=last_block.hash)

        proof = self.proof_of_work(new_block)
        self.add_block(new_block, proof)
        
        with self.lock:
            self.unconfirmed_transactions = []
        
        logger.info(f"Block #{new_block.index} mined successfully.")
        return new_block.index

if __name__ == "__main__":
    ledger = SupplyChainLedger(difficulty=3)
    ledger.add_transaction("Factory_A", "Distributor_B", "PART_9921", "Manufactured")
    ledger.add_transaction("Distributor_B", "Retailer_C", "PART_9921", "Shipped")
    
    logger.info("Starting mining process...")
    ledger.mine()
    
    print(f"Chain length: {len(ledger.chain)}")
    print(f"Last block hash: {ledger.last_block.hash}")
