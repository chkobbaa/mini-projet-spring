package com.rayen.games.repos;

import java.util.List;
import java.util.Optional;

import org.springframework.data.jpa.repository.JpaRepository;

import com.rayen.games.model.Image;

public interface ImageRepository extends JpaRepository<Image, Long> {
    List<Image> findByGameIdGameOrderByIdImageAsc(Long idGame);
    Optional<Image> findFirstByGameIdGameOrderByIdImageAsc(Long idGame);
}
