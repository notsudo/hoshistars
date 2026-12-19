package com.hoshi.api;

import org.mockito.Mockito;
import org.junit.jupiter.api.Test;
import java.util.List;
import java.util.Optional;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.PageRequest;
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
        Mockito.when(movieRepository.findAll(PageRequest.of(1,20))).thenReturn(new PageImpl<>(List.of(inception)));

        mockMvc.perform(get("/api/movies").param("page", "1"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$[0].title").value("Inception"))
                .andExpect(jsonPath("$[0].year").value(2010));
    }

    @Test
    void listMoviesDefaultsToFirstPage() throws Exception {
        MovieEntity dune = new MovieEntity(438631, "Dune", 2021, "Desert planet", "", 155);
        Mockito.when(movieRepository.findAll(PageRequest.of(0,20)))
        .thenReturn(new PageImpl<>(List.of(dune)));

        mockMvc.perform(get("/api/movies"))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$[0].title").value("Dune"));
    }

    @Test
    void getMovieReturns404WhenMissing() throws Exception {
        Mockito.when(movieRepository.findById(999L)).thenReturn(Optional.empty());

        mockMvc.perform(get("/api/movies/999"))
                .andExpect(status().isNotFound());
    }

    @Test
    void listMoviesRejectsNegativePage() throws Exception {
        mockMvc.perform(get("/api/movies").param("page", "-1"))
                .andExpect(status().isBadRequest());
    }

}
