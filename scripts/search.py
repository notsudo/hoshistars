import sys
import psycopg
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("BAAI/bge-small-en-v1.5")

query = sys.argv[1]
embedding = model.encode(
    "Represent this sentence for searching relevant passages: " + query,
    normalize_embeddings=True,
)

with psycopg.connect("postgresql://hoshi:hoshi_dev@localhost:5432/hoshi") as conn:
    rows = conn.execute(
        """
        SELECT title, release_year, embedding <=> %s::vector AS distance
        FROM movies
        WHERE embedding IS NOT NULL
        ORDER BY distance ASC
        LIMIT 10
        """,
        (str(embedding.tolist()),),
    ).fetchall()

for title, year, distance in rows:
    print(f"{distance:.3f} {title} ({year})")
