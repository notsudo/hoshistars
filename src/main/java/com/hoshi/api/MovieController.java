package com.hoshi.api;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class MovieController {

    @GetMapping("/api/movies/sample")
    public Movie sample() {
        return new Movie(1L, "Spirited Away", 2001, "");
    }

}
