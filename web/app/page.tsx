import { Suspense } from "react";
import MovieResults from "@/components/MovieResults";
import SearchBox from "@/components/SearchBox";

export default function Home({ searchParams }: { searchParams: Promise<{q?: string}>}) {

  return (
    <div>
      <h1>Hoshi</h1>
      <SearchBox/>
      <Suspense fallback={<p>Searching...</p>}>
      <MovieResults searchParams={searchParams}/>
      </Suspense>
    </div>
  );
}
