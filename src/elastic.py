from elasticsearch import AsyncElasticsearch

from src.config import settings

REPORTS_INDEX = "reports"

_es_client: AsyncElasticsearch | None = None


async def get_elastic() -> AsyncElasticsearch:
    global _es_client
    if _es_client is None:
        _es_client = AsyncElasticsearch(settings.elasticsearch_url)
    return _es_client


async def close_elastic() -> None:
    global _es_client
    if _es_client is not None:
        await _es_client.close()
        _es_client = None


async def search_report_ids(query: str, limit: int = 20) -> list[int]:
    """
    Ищет ID отчётов в Elasticsearch с нечётким поиском по title и description.
    Возвращает список id, отсортированный по убыванию релевантности.
    """
    es = await get_elastic()
    response = await es.search(
        index=REPORTS_INDEX,
        size=limit,
        query={
            "multi_match": {
                "query": query,
                "fields": ["title^2", "description"],
                "fuzziness": "AUTO",
                "type": "best_fields",
            }
        },
    )
    # _id документа в ES = id из Postgres (благодаря document_id в Logstash)
    return [int(hit["_id"]) for hit in response["hits"]["hits"]]