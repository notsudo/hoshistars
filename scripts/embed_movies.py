import psycopg
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("BAAI/bge-small-en-v1.5")

with psycopg.connect("postgresql://hoshi:hoshi_dev@localhost:5432/hoshi") as conn:
    rows = conn.execute(
        "SELECT id, title, overview, keywords FROM movies WHERE overview <> '' AND embedding IS NULL"
    ).fetchall()
    print("movies to embed:", len(rows))

    texts = [f"{title}. {overview} Keywords: {keywords}" for (id,title,overview,keywords) in rows]
    embeddings = model.encode(texts, normalize_embeddings=True, show_progress_bar=True)

    for(id,title,overview,keywords), embedding in zip(rows,embeddings):
        conn.execute(
            "UPDATE movies SET embedding = %s::vector WHERE id = %s",
            (str(embedding.tolist()), id),
        )
    conn.commit()
    print("done")
