
import { searchMovies } from "@/lib/movies";
import MovieCard from "./MovieCard";

export default async function MovieResults({ searchParams }: { searchParams: Promise<{q?: string}>}) {
  const {q} = await searchParams;
  const movies = await searchMovies(q || "cozy");
  return (
    <div>
      {movies.map((movie) => (
        <MovieCard key={movie.id} title={movie.title} year={movie.year} poster_url={movie.poster_url} />
      ))}
    </div>
  );
}
