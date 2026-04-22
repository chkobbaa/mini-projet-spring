package com.rayen.games.service;

import java.util.List;
import org.springframework.data.domain.Page;
import com.rayen.games.dto.GameDTO;
import com.rayen.games.model.Genre;
import com.rayen.games.model.games;

public interface gamesService {

    games saveGame(games i);
    games updateGame(games i);
    void deleteGame(games i);
    void deleteGameById(Long id);
    games getGame(Long id);
    List<games> getAllGames();
    Page<games> getAllGamesParPage(int page, int size);

    List<games> findByNomGame(String nom);
    List<games> findByNomGameContains(String nom);
    List<games> findByNomPrix(String nom, Double prix);
    List<games> findByGenre(Genre g);
    List<games> findByGenreIdGenre(Long id);
    List<games> findByOrderByNomGameAsc();
    List<games> trierGamesNomsPrix();
    List<Genre> getAllGenres();

    GameDTO convertEntityToDto(games game);
    games convertDtoToEntity(GameDTO dto);
    GameDTO saveGameDTO(GameDTO dto);
    GameDTO getGameDTO(Long id);
}