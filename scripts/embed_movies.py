import psycopg
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("BAAI/bge-small-en-v1.5")

with psycopg.connect("postgresql://hoshi:hoshi_dev@localhost:5432/hoshi") as conn:
    rows = conn.execute(
        "SELECT id, title, overview FROM movies WHERE overview <> '' AND embedding IS NULL"
    ).fetchall()
    print("movies to embed:", len(rows))

    texts = [f"{title}. {overview}" for (id,title,overview) in rows]
    embeddings = model.encode(texts, normalize_embeddings=True, show_progress_bar=True)

    for(id,title,overview), embedding in zip(rows,embeddings):
        conn.execute(
            "UPDATE movies SET embedding = %s::vector WHERE id = %s",
            (str(embedding.tolist()), id),
        )
    conn.commit()
    print("done")
