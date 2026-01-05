from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Any
import httpx
import os
from .router import ConsistentHashRouter

app = FastAPI(title="Distributed KV Router")

# Configuration (In real life, load from env or config file)
NODES = [
    "http://node1:8001",
    "http://node2:8001",
    "http://node3:8001"
]

router = ConsistentHashRouter(NODES)

class KeyValue(BaseModel):
    key: str
    value: Any

@app.get("/get/{key}")
async def get_proxy(key: str):
    target_node = router.get_node(key)
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.get(f"{target_node}/get/{key}")
            if resp.status_code == 404:
                raise HTTPException(status_code=404, detail="Key not found")
            return resp.json()
    except httpx.RequestError:
        raise HTTPException(status_code=502, detail=f"Node {target_node} unavailable")

@app.post("/put")
async def put_proxy(kv: KeyValue):
    # In a real system, we would replicate to N nodes here.
    # For now, we write to the primary owner.
    target_node = router.get_node(kv.key)
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.post(f"{target_node}/put", json=kv.dict())
            return {"status": "success", "node": target_node, "data": resp.json()}
    except httpx.RequestError:
        raise HTTPException(status_code=502, detail=f"Node {target_node} unavailable")
