import MovieCard from "@/components/MovieCard";
 const movies = [
  { id: 1, title: "Up", year: 2009 },
  { id: 2, title: "Doomsday", year:2026 },
  { id: 3, title: "Dune 3", year: 2026 }
 ]
export default function Home() {
  return (
    <div>
      <h1>Hoshi</h1>
      {movies.map((movie) => (
        <MovieCard key={movie.id} title={movie.title} year={movie.year}/>
      ))}
    </div>
  );
}
