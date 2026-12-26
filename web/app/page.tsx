import MovieCard from "@/components/MovieCard";
import { searchMovies } from "@/lib/movies";
export default async function Home() {
    let movies = await searchMovies("cozy")
  return (
    <div>
      <h1>Hoshi</h1>
      {movies.map((movie) => (
        <MovieCard key={movie.id} title={movie.title} year={movie.year | n}/>
      ))}
    </div>
  );
}
