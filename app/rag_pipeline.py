from app.retrievers.hybrid_search import hybrid_search
from app.reranker.rerank import rerank
from app.utils.context_builder import build_context
from app.llm.bedrock_llm import generate_answer


async def run_rag_pipeline(query: str, filters: dict):

    # Step 1 retrieval
    retrieved_docs = await hybrid_search(query, filters)

    # Step 2 rerank
    top_docs = rerank(query, retrieved_docs)

    # Step 3 build context
    context = build_context(top_docs)

    # Step 4 LLM answer
    answer = await generate_answer(query, context)

    return {
        "answer": answer,
        "sources": top_docs
    }