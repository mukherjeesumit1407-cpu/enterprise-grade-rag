from opensearchpy import OpenSearch
from app.config import settings
from app.utils.embeddings import get_embedding


client = OpenSearch(
    hosts=[settings.OPENSEARCH_HOST]
)


def build_filter_clauses(filters: dict):
    """
    Convert metadata filters into OpenSearch filter clauses
    """
    clauses = []

    if not filters:
        return clauses

    for key, value in filters.items():

        field = f"metadata.{key}"

        # list support
        if isinstance(value, list):
            clauses.append({
                "terms": {
                    field: value
                }
            })

        # range queries
        elif isinstance(value, dict):
            clauses.append({
                "range": {
                    field: value
                }
            })

        # exact match
        else:
            clauses.append({
                "term": {
                    field: value
                }
            })

    return clauses


async def vector_search(query, filters):

    embedding = get_embedding(query)

    filter_clauses = build_filter_clauses(filters)

    body = {
        "size": 50,
        "query": {
            "bool": {
                "filter": filter_clauses,
                "must": {
                    "knn": {
                        "embedding": {
                            "vector": embedding,
                            "k": 50
                        }
                    }
                }
            }
        }
    }

    response = client.search(
        body=body,
        index="documents"
    )

    return [
        {
            "id": hit["_id"],
            "text": hit["_source"]["text"],
            "score": hit["_score"],
            "metadata": hit["_source"]["metadata"]
        }
        for hit in response["hits"]["hits"]
    ]