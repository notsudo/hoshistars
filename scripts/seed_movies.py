import os
import requests
import psycopg


token = os.environ["TMDB_API_KEY"]

response = requests.get("https://api.themoviedb.org/3/movie/129",headers={"Authorization": f"Bearer {token}"},
timeout=10)

print(response.status_code)

movie = response.json()
print(movie["title"])

release_date = movie["release_date"]

release_year = (int(release_date[:4]) if release_date else None)
poster_url = "https://image.tmdb.org/t/p/w500" + movie["poster_path"]

print(release_year)
print(poster_url)

with psycopg.connect("postgresql://hoshi:hoshi_dev@localhost:5432/hoshi") as conn:
    conn.execute(
        """
        INSERT INTO movies (tmdb_id, title, release_year, poster_url)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (tmdb_id) DO UPDATE SET poster_url = EXCLUDED.poster_url
        """,
        (movie["id"], movie["title"], release_year, poster_url),
    )

print("saved!")
