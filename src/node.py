from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
import sys

app = FastAPI()

# In-memory storage
store: Dict[str, Any] = {}

class KeyValue(BaseModel):
    key: str
    value: Any

@app.get("/health")
async def health():
    return {"status": "healthy", "count": len(store)}

@app.get("/get/{key}")
async def get_key(key: str):
    if key not in store:
        raise HTTPException(status_code=404, detail="Key not found")
    return {"key": key, "value": store[key]}

@app.post("/put")
async def put_key(kv: KeyValue):
    store[kv.key] = kv.value
    return {"status": "ok", "key": kv.key}

@app.delete("/delete/{key}")
async def delete_key(key: str):
    if key in store:
        del store[key]
        return {"status": "deleted", "key": key}
    raise HTTPException(status_code=404, detail="Key not found")

if __name__ == "__main__":
    import uvicorn
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8001
    uvicorn.run(app, host="0.0.0.0", port=port)
