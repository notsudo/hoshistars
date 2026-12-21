import os
import requests
import psycopg


token = os.environ["TMDB_API_KEY"]

with psycopg.connect("postgresql://hoshi:hoshi_dev@localhost:5432/hoshi") as conn:
    for path in ["movie/popular", "discover/movie"]:
        for page in range(1,251):
            response = requests.get(
                f"https://api.themoviedb.org/3/{path}",
                headers={"Authorization": f"Bearer {token}"},
                params={"page": page, "sort_by": "vote_count.desc"},
                timeout=10,
            )

            response.raise_for_status()

            for movie in response.json()["results"]:
                release_date = movie.get("release_date")
                release_year = (int(release_date[:4]) if release_date else None)

                poster_path = movie["poster_path"]
                poster_url = "https://image.tmdb.org/t/p/w500" + poster_path if poster_path else None

                conn.execute(
                    """
                    INSERT INTO movies (tmdb_id, title, release_year, poster_url, overview, vote_count)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    ON CONFLICT (tmdb_id) DO UPDATE SET poster_url = EXCLUDED.poster_url, overview = EXCLUDED.overview, title = EXCLUDED.title, release_year = EXCLUDED.release_year, vote_count = EXCLUDED.vote_count
                    """,
                    (movie["id"], movie["title"], release_year, poster_url, movie["overview"], movie["vote_count"])
                )
            conn.commit()
            print("saved", path, "page", page)
