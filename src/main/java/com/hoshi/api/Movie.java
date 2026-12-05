package com.hoshi.api;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class Movie {
    public  Movie(long id, String title, int year, String posterUrl) {
        @GetMapping("/api/movies/sample")
        public Movie sample() {
            sam = new Movie(1, "Spirited Way", 2001, "")
            return sam
        }
    }
}
