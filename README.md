# Distributed Key-Value Store

## Overview
A lightweight, sharded key-value store inspired by DynamoDB and Cassandra. This project demonstrates core distributed systems concepts:
- **Consistent Hashing:** Evenly distributes data across multiple nodes.
- **Replication:** Data is replicated to `N` nodes for fault tolerance.
- **Gossip Protocol:** (Simulated) Nodes communicate their health status.
- **HTTP API:** RESTful interface for `GET`, `PUT`, and `DELETE`.

## Architecture
- **Router:** A smart client that hashes keys and directs requests to the correct node(s).
- **Node:** An independent storage unit with an in-memory map.
- **Replicator:** Ensures data consistency across nodes.

## Tech Stack
- **Language:** Python 3.10+ (AsyncIO)
- **Framework:** FastAPI
- **Containerization:** Docker & Docker Compose
- **Testing:** Pytest with async support

## Quick Start
1. **Start the Cluster:**
   ```bash
   docker-compose up --build
   ```
   This spins up 3 storage nodes and 1 router.

2. **Write Data:**
   ```bash
   curl -X POST http://localhost:8000/put -d '{"key": "user:1", "value": "Alice"}'
   ```

3. **Read Data:**
   ```bash
   curl http://localhost:8000/get/user:1
   ```
