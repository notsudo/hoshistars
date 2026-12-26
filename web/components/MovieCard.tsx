

export default function MovieCard({title, year}: {title:string; year: number | null }) {
    return (
        <div>
        <h2>{title}</h2>
        <p>{year}</p>
        </div>
    )
}
