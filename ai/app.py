import psycopg
from fastapi import FastAPI, Query
from sentence_transformers import SentenceTransformer

app = FastAPI()
model = SentenceTransformer("BAAI/bge-small-en-v1.5")

@app.get('/search')
def search(q: str = Query(min_length=1, max_length=200)):
    embedding = model.encode(
        "Represent this sentence for searching relevant passages: " + q,
        normalize_embeddings=True,
    )
    with psycopg.connect("postgresql://hoshi:hoshi_dev@localhost:5432/hoshi") as conn:
        rows = conn.execute(
        """
        SELECT id, title, release_year, embedding <=> %s::vector AS distance
        FROM movies
        WHERE embedding IS NOT NULL
        ORDER BY distance ASC
        LIMIT 10
        """,
        (str(embedding.tolist()),),
        ).fetchall()

    return [
        {"id": id, "title": title, "year": year, "distance": distance}
        for (id,title, year, distance) in rows
    ]
