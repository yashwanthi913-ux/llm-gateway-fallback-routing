
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.gateway import generate_response

app = FastAPI(
    title="LLM Gateway with Fallback Routing",
    description="Reliable multi-provider AI gateway",
    version="1.0.0"
)


class Query(BaseModel):
    prompt: str = Field(
        min_length=1,
        max_length=10000
    )


@app.get("/")
def home():
    return {
        "project": "LLM Gateway with Fallback Routing",
        "status": "running",
        "message": "Welcome to the LLM Gateway API"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "LLM Gateway"
    }


@app.post("/generate")
def generate(query: Query):

    result = generate_response(query.prompt)

    if result["answer"] is None:
        raise HTTPException(
            status_code=503,
            detail=result
        )

    return result
