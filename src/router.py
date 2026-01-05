import mmh3
from typing import List

class ConsistentHashRouter:
    def __init__(self, nodes: List[str], replicas: int = 3):
        """
        nodes: List of node URLs (e.g., ["http://node1:8001", "http://node2:8002"])
        replicas: Number of virtual nodes per physical node to balance load.
        """
        self.replicas = replicas
        self.ring = {}
        self.sorted_keys = []
        
        for node in nodes:
            self.add_node(node)

    def add_node(self, node: str):
        for i in range(self.replicas):
            key = self._hash(f"{node}:{i}")
            self.ring[key] = node
            self.sorted_keys.append(key)
        self.sorted_keys.sort()

    def remove_node(self, node: str):
        for i in range(self.replicas):
            key = self._hash(f"{node}:{i}")
            del self.ring[key]
            self.sorted_keys.remove(key)

    def get_node(self, key: str) -> str:
        if not self.ring:
            return None
        
        hash_val = self._hash(key)
        
        # Binary search could be used here for O(log N)
        # Linear search for simplicity O(N)
        for k in self.sorted_keys:
            if hash_val <= k:
                return self.ring[k]
        
        # Wrap around to the first node
        return self.ring[self.sorted_keys[0]]

    def _hash(self, key: str) -> int:
        return mmh3.hash(key)
