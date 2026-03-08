
from fastapi import FastAPI

app = FastAPI(title="Hybrid Coach Platform")

@app.get("/health")
async def health():
    return {"status": "ok"}
