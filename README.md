# Blockchain-based Supply Chain Integrity Ledger

## Overview
An immutable, decentralized ledger for tracking item provenance and integrity throughout a supply chain.

## Technical Stack
- **Engine**: Python-based Blockchain core.
- **Security**: SHA-256 Hashing, Proof-of-Work (PoW) consensus.
- **Concurrency**: Thread-safe transaction pooling.
- **Logging**: Industrial JSON formatting for audit trails.

## Features
- **Immutable Audit Trail**: Once a block is mined, item history cannot be altered without re-mining the entire chain.
- **Consensus Mechanism**: Proof-of-Work ensures computational commitment to data integrity.
- **JSON Logs**: Every transaction and mining event is logged in a machine-readable format.

## Architecture
```mermaid
graph LR
    T[Transaction] --> P[Mempool]
    P --> M[Miner]
    M --> PoW{Proof of Work}
    PoW --> |Success| B[New Block]
    B --> C[Blockchain]
```

## Setup
```bash
python ledger_engine.py
```
