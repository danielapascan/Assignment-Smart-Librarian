import json
import openai
import chromadb
from chromadb.utils import embedding_functions
import os

with open('data/book_summaries.txt', 'r') as f:
    books = json.load(f)

client = chromadb.Client()
collection = client.create_collection(name="book_summaries")


api_key = os.getenv("OPENAI_API_KEY")

openai_ef = embedding_functions.OpenAIEmbeddingFunction(
    api_key=api_key,
    model_name="text-embedding-3-small"
)

for idx, book in enumerate(books):
    content = book["summary"]
    collection.add(
        ids=[str(idx)],
        documents=[content],
        metadatas=[{"title": book['title']}]
    )

def search_books_by_theme(query: str):
    results = collection.query(
        query_texts=[query],
        n_results=3
    )
    return results
