package com.rayen.games;

import java.util.List;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import com.rayen.games.model.Genre;
import com.rayen.games.model.games;
import com.rayen.games.repos.GenreRepository;
import com.rayen.games.repos.gamesRepository;

@SpringBootTest
class GamesApplicationTests {

    @Autowired
    private gamesRepository gameRepository;

    @Autowired
    private GenreRepository genreRepository;

    @Test
    public void testCreateGenre() {
        genreRepository.save(new Genre(null, "Action", "Jeu d'Action", null));
        genreRepository.save(new Genre(null, "Sport", "Jeu de Sport", null));
        genreRepository.save(new Genre(null, "RPG", "Jeu de RPG", null));
    }

    // ✅ Créer des games avec genres
    @Test
    public void testCreateGame() {
        Genre action = genreRepository.findById(1L).get();
        games inst = new games(null, "God of War", 1200.0, action);
        gameRepository.save(inst);
    }

    // ✅ Recherche par nom exact
    @Test
    public void testFindByNomGame() {
        List<games> liste = gameRepository.findByNomGame("God of War");
        for (games i : liste)
            System.out.println(i);
    }

    // ✅ Recherche par nom contient
    @Test
    public void testFindByNomGameContains() {
        List<games> liste = gameRepository.findByNomGameContains("tar");
        for (games i : liste)
            System.out.println(i);
    }

    // ✅ Recherche par nom et prix
    @Test
    public void testFindByNomPrix() {
        List<games> liste = gameRepository.findByNomPrix("God of War", 1000.0);
        for (games i : liste)
            System.out.println(i);
    }

    @Test
    public void testFindByGenre() {
        Genre genre = new Genre();
        genre.setIdGenre(1L);
        List<games> liste = gameRepository.findByGenre(genre);
        for (games i : liste)
            System.out.println(i);
    }

    @Test
    public void testFindByGenreIdGenre() {
        List<games> liste = gameRepository.findByGenreIdGenre(1L);
        for (games i : liste)
            System.out.println(i);
    }

    @Test
    public void testFindByOrderByNomGameAsc() {
        List<games> liste = gameRepository.findByOrderByNomGameAsc();
        for (games i : liste)
            System.out.println(i);
    }

    // ✅ Tri par nom et prix
    @Test
    public void testTrierGamesNomsPrix() {
        List<games> liste = gameRepository.trierGamesNomsPrix();
        for (games i : liste)
            System.out.println(i);
    }
}