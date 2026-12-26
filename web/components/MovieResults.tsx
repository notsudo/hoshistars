
import { searchMovies } from "@/lib/movies";
import MovieCard from "./MovieCard";

export default async function MovieResults({ searchParams }: { searchParams: Promise<{q?: string}>}) {
  let movies;
  const {q} = await searchParams;
  try {
    movies = await searchMovies(q || "cozy");
  } catch {
    return <p>Movie Search is down right now.</p>
  }

  return (
    <div>
      {movies.map((movie) => (
        <MovieCard key={movie.id} title={movie.title} year={movie.year} poster_url={movie.poster_url} />
      ))}
    </div>
  );
}
