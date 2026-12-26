
import { searchMovies } from "@/lib/movies";
import MovieCard from "./MovieCard";
export default async function MovieResults() {
  await new Promise((resolve) => setTimeout(resolve,3000))
  const movies = await searchMovies("cozy");
  return (
    <div>
      {movies.map((movie) => (
        <MovieCard key={movie.id} title={movie.title} year={movie.year} />
      ))}
    </div>
  );
}
