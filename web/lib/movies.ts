export type Movie = {id: number; title: string; year: number | null; poster_url: string | null;}

export async function searchMovies(query: string): Promise<Movie[]> {
    query =  encodeURIComponent(query)
    const response = await fetch(`http://localhost:8000/search?q=${query}`);
    if (!response.ok) {
        throw new Error("Could not get movies")
    }
    return response.json();
}
