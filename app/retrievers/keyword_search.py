from opensearchpy import OpenSearch
from app.config import settings


client = OpenSearch(
    hosts=[settings.OPENSEARCH_HOST]
)


def build_filter_clauses(filters: dict):

    clauses = []

    if not filters:
        return clauses

    for key, value in filters.items():

        field = f"metadata.{key}"

        if isinstance(value, list):
            clauses.append({
                "terms": {
                    field: value
                }
            })

        elif isinstance(value, dict):
            clauses.append({
                "range": {
                    field: value
                }
            })

        else:
            clauses.append({
                "term": {
                    field: value
                }
            })

    return clauses


async def keyword_search(query, filters):

    filter_clauses = build_filter_clauses(filters)

    body = {
        "size": 50,
        "query": {
            "bool": {
                "must": [
                    {
                        "match": {
                            "text": query
                        }
                    }
                ],
                "filter": filter_clauses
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