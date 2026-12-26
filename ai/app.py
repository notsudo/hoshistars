import psycopg
from fastapi import FastAPI, Query
from sentence_transformers import SentenceTransformer

app = FastAPI()
model = SentenceTransformer("BAAI/bge-small-en-v1.5")
POPULARITY_WEIGHT = 0.02

@app.get('/search')
def search(q: str = Query(min_length=1, max_length=200)):
    embedding = model.encode(
        "Represent this sentence for searching relevant passages: " + q,
        normalize_embeddings=True,
    )
    with psycopg.connect("postgresql://hoshi:hoshi_dev@localhost:5432/hoshi") as conn:
        rows = conn.execute(
            """
            SELECT id, title, release_year, distance, poster_url
            FROM (
                SELECT id, title, release_year, vote_count, poster_url,
                       embedding <=> %s::vector AS distance
                FROM movies
                WHERE embedding IS NOT NULL
                ORDER BY distance ASC
                LIMIT 50
            ) AS nearest
            ORDER BY (1 - distance) + %s * ln(1 + COALESCE(vote_count, 0)) DESC
            LIMIT 10
            """,
            (str(embedding.tolist()), POPULARITY_WEIGHT),
        ).fetchall()

    return [
        {"id": id, "title": title, "year": year, "distance": distance, "poster_url": poster_url}
        for (id,title, year, distance, poster_url) in rows
    ]
