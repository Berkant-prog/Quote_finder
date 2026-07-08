import os
from elasticsearch import AsyncElasticsearch

INDEX_NAME = "quotes"
ES_URL = os.getenv("ES_URL", "http://localhost:9200")

es_client = AsyncElasticsearch(ES_URL)

MAPPING = {
    "properties": {
        "text": {"type": "text"},
        "author": {"type": "keyword"},
        "tags": {"type": "keyword"},
    }
}

async def init_index():
    if not await es_client.indices.exists(index=INDEX_NAME):
        await es_client.indices.create(index=INDEX_NAME, mappings=MAPPING)