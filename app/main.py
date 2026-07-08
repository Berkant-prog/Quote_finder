from uuid import UUID
from fastapi import FastAPI, HTTPException
from app.models import Quote, QuoteCreate
from app import storage
from app.es_client import init_index

app = FastAPI(title="QuoteFinder")

@app.on_event("startup")
async def startup():
    await init_index()

@app.post("/quotes", response_model=Quote, status_code=201)
async def create_quote(payload: QuoteCreate):
    return await storage.add_quote(payload)

@app.get("/quotes/{quote_id}", response_model=Quote)
async def get_quote(quote_id: UUID):
    quote = await storage.get_quote(quote_id)
    if quote is None:
        raise HTTPException(status_code=404, detail="Quote not found")
    return quote

@app.get("/search", response_model=list[Quote])
async def search_quotes(q: str):
    return await storage.search_quotes(q)

@app.delete("/quotes/{quote_id}", response_model=Quote)
async def delete_quote(quote_id: UUID):
    quote = await storage.delete_quote(quote_id)
    if quote is None:
        raise HTTPException(status_code=404, detail="Quote not found")
    return quote