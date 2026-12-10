package com.hoshi.api;

import org.mockito.Mockito;
import org.junit.jupiter.api.Test;
import java.util.List;
import java.util.Optional;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

class MovieControllerTest {
    private final MovieRepository movieRepository = Mockito.mock(MovieRepository.class);
    private final MockMvc mockMvc = MockMvcBuilders.standaloneSetup(new MovieController(movieRepository)).build();

    @Test
    void sampleReturnSprirtedAway() throws Exception {
        mockMvc.perform(get("/api/movies/sample"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.title").value("Spirited Away"))
                .andExpect(jsonPath("$.year").value(2001));

    }

    @Test
    void listMoviesReturnsMoviesFromRepository() throws Exception {
        MovieEntity inception = new MovieEntity(27205, "Inception", 2010, "Dream heist", "", 148);
        Mockito.when(movieRepository.findAll()).thenReturn(List.of(inception));

        mockMvc.perform(get("/api/movies"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$[0].title").value("Inception"))
                .andExpect(jsonPath("$[0].year").value(2010));
    }

    @Test
    void getMovieReturns404WhenMissing() throws Exception {
        Mockito.when(movieRepository.findById(999L)).thenReturn(Optional.empty());

        mockMvc.perform(get("/api/movies/999"))
                .andExpect(status().isNotFound());
    }

}
