package com.hoshi.api;

import jakarta.persistence.*;

@Entity
@Table(name = "movies")
public class MovieEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "tmdb_id", unique = true)
    private Integer tmdbId;

    @Column(nullable = false)
    private String title;

    @Column(name = "release_year")
    private Integer releaseYear;

    private String overview;

    @Column(name = "poster_url")
    private String posterUrl;

    @Column(name = "runtime_minutes")
    private Integer runtimeMinutes;

    protected MovieEntity() {

    }

    public MovieEntity(Integer tmdbId, String title, Integer releaseYear, String overview, String posterUrl,
            Integer runtimeMinutes) {
        this.tmdbId = tmdbId;
        this.title = title;
        this.releaseYear = releaseYear;
        this.overview = overview;
        this.posterUrl = posterUrl;
        this.runtimeMinutes = runtimeMinutes;
    }

    public Long getId() {
        return id;
    }

    public Integer getTmdbId() {
        return tmdbId;
    }

    public String getTitle() {
        return title;
    }

    public Integer getReleaseYear() {
        return releaseYear;
    }

    public String getOverview() {
        return overview;
    }

    public String getPosterUrl() {
        return posterUrl;
    }

    public Integer getRuntimeMinutes() {
        return runtimeMinutes;
    }

}