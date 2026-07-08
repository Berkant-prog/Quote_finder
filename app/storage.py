from uuid import UUID, uuid4
from app.models import Quote, QuoteCreate
from app.es_client import es_client, INDEX_NAME

async def add_quote(data: QuoteCreate) -> Quote:
    quote = Quote(id=uuid4(), **data.model_dump())
    await es_client.index(
        index=INDEX_NAME,
        id=str(quote.id),
        document=quote.model_dump(mode="json"),
    )
    return quote

async def get_quote(quote_id: UUID) -> Quote | None:
    try:
        res = await es_client.get(index=INDEX_NAME, id=str(quote_id))
        return Quote(**res["_source"])
    except Exception:
        return None

async def delete_quote(quote_id: UUID) -> Quote | None:
    quote = await get_quote(quote_id)
    if quote is None:
        return None
    await es_client.delete(index=INDEX_NAME, id=str(quote_id))
    return quote

async def search_quotes(query: str) -> list[Quote]:
    res = await es_client.search(
        index=INDEX_NAME,
        query={"match": {"text": query}},
    )
    return [Quote(**hit["_source"]) for hit in res["hits"]["hits"]]