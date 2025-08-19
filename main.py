from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Literal

app = FastAPI()

# Allow your Next.js dev origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class OptimizeRequest(BaseModel):
    provider: Literal["AWS", "GCP", "Azure"]
    monthly_spend: float

@app.get("/")
def root():
    return {"status": "ok"}

@app.post("/optimize")
def optimize(data: OptimizeRequest):
    provider = data.provider
    spend = float(data.monthly_spend)

    factors = {"AWS": 0.20, "GCP": 0.18, "Azure": 0.17}
    est = round(spend * factors.get(provider, 0.15), 2)

    return {
        "provider": provider,
        "monthly_spend": spend,
        "estimated_savings": est,
    }
