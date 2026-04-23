package com.rayen.games.controllers;

import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestMethod;
import org.springframework.web.bind.annotation.RestController;
import com.rayen.games.model.games;
import com.rayen.games.service.gamesService;

@RestController
@RequestMapping("/api")
@CrossOrigin
public class GameRESTController {

    @Autowired
    gamesService gameService;

    @RequestMapping(path="all", method=RequestMethod.GET)
    public List<games> getAllGames() {
        return gameService.getAllGames();
    }

    @RequestMapping(value="/getbyid/{id}", method = RequestMethod.GET)
    public games getGameById(@PathVariable("id") Long id) {
        return gameService.getGame(id);
    }

    @RequestMapping(path="/addgame", method = RequestMethod.POST)
    public games createGame(@RequestBody games game) {
        return gameService.saveGame(game);
    }

    @RequestMapping(path="/updategame", method = RequestMethod.PUT)
    public games updateGame(@RequestBody games game) {
        return gameService.updateGame(game);
    }

    @RequestMapping(value="/delgame/{id}", method = RequestMethod.DELETE)
    public void deleteGame(@PathVariable("id") Long id) {
        gameService.deleteGameById(id);
    }

    @RequestMapping(value="/gamesgenre/{idGenre}", method = RequestMethod.GET)
    public List<games> getGamesByGenreId(@PathVariable("idGenre") Long idGenre) {
        return gameService.findByGenreIdGenre(idGenre);
    }

    @RequestMapping(value="/gamesByName/{nom}", method = RequestMethod.GET)
    public List<games> findByNomGameContains(@PathVariable("nom") String nom) {
        return gameService.findByNomGameContains(nom);
    }
}
