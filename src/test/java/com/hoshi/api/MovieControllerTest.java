package com.hoshi.api;

import org.junit.jupiter.api.Test;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

class MovieControllerTest {
    private final MockMvc mockMvc = MockMvcBuilders.standaloneSetup(new MovieController()).build();

    @Test
    void sampleReturnSprirtedAway() throws Exception {
        mockMvc.perform(get("/api/movies/sample"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.title").value("Spirited Away"))
                .andExpect(jsonPath("$.year").value(2001));

    }
}
