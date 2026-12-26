
export default function SearchBox() {
    return (
        <form >
            <input name="q" aria-label="Search Movies"  maxLength={200} placeholder="Search a movie" />
            <button>Search</button>
        </form>
    )
}
