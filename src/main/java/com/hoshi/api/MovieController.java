package com.hoshi.api;

import java.util.List;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.data.domain.PageRequest;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.http.HttpStatus;
import org.springframework.web.server.ResponseStatusException;

@RestController
public class MovieController {

    private final MovieRepository movieRepository;

    public MovieController(MovieRepository movieRepository) {
        this.movieRepository = movieRepository;
    }

    @GetMapping("/api/movies/sample")
    public Movie sample() {
        return new Movie(1L, "Spirited Away", 2001, "");
    }

    @GetMapping("/api/movies")
    public List<Movie> listMovies(@RequestParam(defaultValue = "0")int page) {
        if (page < 0) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "page must be 0 or more");
        }
        return movieRepository.findAll(PageRequest.of(page,20)).stream()
                .map(this::toDto)
                .toList();
    }

    @GetMapping("/api/movies/{id}")
    public ResponseEntity<Movie> getMovie(@PathVariable Long id) {
        return movieRepository.findById(id)
                .map(this::toDto)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }

    private Movie toDto(MovieEntity entity) {
        long id = entity.getId() != null ? entity.getId() : 0L;
        int year = entity.getReleaseYear() != null ? entity.getReleaseYear() : 0;
        String poster = entity.getPosterUrl() != null ? entity.getPosterUrl() : "";
        return new Movie(id, entity.getTitle(), year, poster);
    }

}
