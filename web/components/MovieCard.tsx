

export default function MovieCard({title, year, poster_url}: {title:string; year: number | null; poster_url: string | null }) {
    return (
        <div>
        {poster_url ? <img src={poster_url} alt={title} width={200}></img> : <p>No Poster</p>}
        <h2>{title}</h2>
        <p>{year}</p>
        </div>
    )
}
