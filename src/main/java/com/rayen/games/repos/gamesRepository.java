package com.rayen.games.repos;

import java.util.List;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import com.rayen.games.model.Genre;
import com.rayen.games.model.games;

public interface gamesRepository extends JpaRepository<games, Long> {

    
    List<games> findByNomGame(String nom);

    List<games> findByNomGameContains(String nom);

    @Query("select i from games i where i.nomGame like %?1 and i.prixGame > ?2")
    List<games> findByNomPrix(String nom, Double prix);

    @Query("select i from games i where i.nomGame like %:nom and i.prixGame > :prix")
    List<games> findByNomPrixParam(@Param("nom") String nom, @Param("prix") Double prix);

    @Query("select i from games i where i.genre = ?1")
    List<games> findByGenre(Genre genre);

    List<games> findByGenreIdGenre(Long id);

    List<games> findByOrderByNomGameAsc();

    @Query("select i from games i order by i.nomGame ASC, i.prixGame DESC")
    List<games> trierGamesNomsPrix();

    Page<games> findAll(Pageable pageable);
}