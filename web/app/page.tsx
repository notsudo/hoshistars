import { Suspense } from "react";
import MovieResults from "@/components/MovieResults";
export default function Home() {

  return (
    <div>
      <h1>Hoshi</h1>
      <Suspense fallback={<p>Searching...</p>}>
      <MovieResults/>
      </Suspense>
    </div>
  );
}
