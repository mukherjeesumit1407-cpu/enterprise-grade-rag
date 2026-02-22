from fastapi import FastAPI
from pydantic import BaseModel

from app.rag_pipeline import run_rag_pipeline

app = FastAPI()

class QueryRequest(BaseModel):
    query: str
    filters: dict | None = None


@app.post("/ask")
async def ask_question(req: QueryRequest):

    result = await run_rag_pipeline(
        query=req.query,
        filters=req.filters or {}
    )

    return result