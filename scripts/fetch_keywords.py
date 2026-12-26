import os
import requests
import psycopg

session = requests.Session()
session.headers["Authorization"] = f"Bearer {os.environ['TMDB_API_KEY']}"

with psycopg.connect("postgresql://hoshi:hoshi_dev@localhost:5432/hoshi") as conn:
    movies = conn.execute("SELECT id, tmdb_id FROM movies WHERE keywords IS NULL").fetchall()
    print("movies to fetch:", len(movies))

    for count, (id,tmdb_id) in enumerate(movies, start=1):
        response = session.get(
            f"https://api.themoviedb.org/3/movie/{tmdb_id}/keywords", timeout=10
        )
        if response.status_code == 404:
            names = []
        else:
            response.raise_for_status()
            names = [keyword["name"] for keyword in response.json()["keywords"]]

        conn.execute("UPDATE movies SET keywords = %s WHERE id = %s", (", ".join(names),id))

        if count % 100 == 0:
            conn.commit()
            print("savd", count)

    conn.commit()
    print("done")
