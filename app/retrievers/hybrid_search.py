import asyncio
from app.retrievers.vector_search import vector_search
from app.retrievers.keyword_search import keyword_search


async def hybrid_search(query, filters):

    vector_task = vector_search(query, filters)
    keyword_task = keyword_search(query, filters)

    vector_results, keyword_results = await asyncio.gather(
        vector_task,
        keyword_task
    )

    combined = {}

    for r in vector_results:
        combined[r["id"]] = r

    for r in keyword_results:
        if r["id"] in combined:
            combined[r["id"]]["score"] += r["score"]
        else:
            combined[r["id"]] = r

    return list(combined.values())