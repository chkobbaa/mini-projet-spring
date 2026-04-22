package com.rayen.games.repos;

import org.springframework.data.jpa.repository.JpaRepository;
import com.rayen.games.model.Genre;

public interface GenreRepository extends JpaRepository<Genre, Long> {
}