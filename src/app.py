from __future__ import annotations

import os
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Cloud-Native AI Ops Gateway", version="0.1.0")


class InferRequest(BaseModel):
    prompt: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/ready")
def ready() -> dict[str, str]:
    # In real systems, check model dependency connectivity.
    return {"status": "ready", "model_endpoint": os.getenv("MODEL_ENDPOINT", "")}


@app.post("/infer")
def infer(req: InferRequest) -> dict[str, str]:
    return {"output": f"stub-inference: {req.prompt[:200]}"}
