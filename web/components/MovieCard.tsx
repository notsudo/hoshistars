

export default function MovieCard({title, year}: {title:string; year: number }) {
    return (
        <div>
        <h2>{title}</h2>
        <p>{year}</p>
        </div>
    )
}
