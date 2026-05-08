package com.rayen.games.service;

import java.util.List;
import org.modelmapper.ModelMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.stereotype.Service;
import com.rayen.games.dto.GameDTO;
import com.rayen.games.model.Genre;
import com.rayen.games.model.games;
import com.rayen.games.repos.GenreRepository;
import com.rayen.games.repos.gamesRepository;

@Service
public class gameServiceImpl implements gamesService {

    @Autowired
    private gamesRepository gameRepository;

    @Autowired
    private GenreRepository genreRepository;

    @Autowired
    private ModelMapper modelMapper;

    @Override
    public games saveGame(games i) {
        return gameRepository.save(i);
    }

    @Override
    public games updateGame(games i) {
        games existingGame = gameRepository.findById(i.getIdGame()).orElseThrow();
        existingGame.setNomGame(i.getNomGame());
        existingGame.setPrixGame(i.getPrixGame());
        existingGame.setDateCreation(i.getDateCreation());
        existingGame.setGenre(i.getGenre());
        return gameRepository.save(existingGame);
    }

    @Override
    public void deleteGame(games i) {
        gameRepository.delete(i);
    }

    @Override
    public void deleteGameById(Long id) {
        gameRepository.deleteById(id);
    }

    @Override
    public games getGame(Long id) {
        return gameRepository.findById(id).get();
    }

    @Override
    public List<games> getAllGames() {
        return gameRepository.findAll();
    }

    @Override
    public Page<games> getAllGamesParPage(int page, int size) {
        return gameRepository.findAll(PageRequest.of(page, size));
    }

    @Override
    public List<games> findByNomGame(String nom) {
        return gameRepository.findByNomGame(nom);
    }

    @Override
    public List<games> findByNomGameContains(String nom) {
        return gameRepository.findByNomGameContains(nom);
    }

    @Override
    public List<games> findByNomPrix(String nom, Double prix) {
        return gameRepository.findByNomPrix(nom, prix);
    }

    @Override
    public List<games> findByGenre(Genre g) {
        return gameRepository.findByGenre(g);
    }

    @Override
    public List<games> findByGenreIdGenre(Long id) {
        return gameRepository.findByGenreIdGenre(id);
    }

    @Override
    public List<games> findByOrderByNomGameAsc() {
        return gameRepository.findByOrderByNomGameAsc();
    }

    @Override
    public List<games> trierGamesNomsPrix() {
        return gameRepository.trierGamesNomsPrix();
    }

    @Override
    public List<Genre> getAllGenres() {
        return genreRepository.findAll();
    }

    @Override
    public GameDTO convertEntityToDto(games game) {
        GameDTO dto = modelMapper.map(game, GameDTO.class);
        if (game.getGenre() != null) {
            dto.setGenreId(game.getGenre().getIdGenre());
            dto.setNomGenre(game.getGenre().getNomGenre());
        }
        return dto;
    }

    @Override
    public games convertDtoToEntity(GameDTO dto) {
        games game = modelMapper.map(dto, games.class);
        if (dto.getGenreId() != null) {
            Genre genre = genreRepository.findById(dto.getGenreId()).orElse(null);
            game.setGenre(genre);
        }
        return game;
    }

    @Override
    public GameDTO saveGameDTO(GameDTO dto) {
        games game = convertDtoToEntity(dto);
        games saved = gameRepository.save(game);
        return convertEntityToDto(saved);
    }

    @Override
    public GameDTO getGameDTO(Long id) {
        games game = gameRepository.findById(id).get();
        return convertEntityToDto(game);
    }
}
