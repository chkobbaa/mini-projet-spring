package com.rayen.games.controllers;

import java.io.IOException;
import java.util.Date;
import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.Page;
import org.springframework.stereotype.Controller;
import org.springframework.ui.ModelMap;
import org.springframework.validation.BindingResult;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.ModelAttribute;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.multipart.MultipartFile;

import com.rayen.games.model.Genre;
import com.rayen.games.model.games;
import com.rayen.games.repos.GenreRepository;
import com.rayen.games.service.ImageService;
import com.rayen.games.service.gamesService;

import jakarta.validation.Valid;

@Controller
public class GameController {

    @Autowired
    gamesService gameService;

    @Autowired
    GenreRepository genreRepository;

    @Autowired
    ImageService imageService;

    @RequestMapping("/myView")
    public String afficherAccueil() {
        return "myView";
    }

    @GetMapping("/ListeGames")
    public String listeGames(ModelMap modelMap,
        @RequestParam(name = "page", defaultValue = "0") int page,
        @RequestParam(name = "size", defaultValue = "5") int size) {

        Page<games> liste = gameService.getAllGamesParPage(page, size);

        modelMap.addAttribute("games", liste);
        modelMap.addAttribute("pages", new int[liste.getTotalPages()]);
        modelMap.addAttribute("currentPage", page);
        modelMap.addAttribute("size", size);

        return "listeGames";
    }

    @GetMapping("/showCreate")
    public String showCreate(ModelMap modelMap) {
        List<Genre> genres = gameService.getAllGenres();
        modelMap.addAttribute("game", new games());
        modelMap.addAttribute("mode", "new");
        modelMap.addAttribute("genres", genres);
        modelMap.addAttribute("page", 0);
        modelMap.addAttribute("size", 5);
        return "formGame";
    }

    @PostMapping("/saveGame")
    public String saveGame(
        @Valid @ModelAttribute("game") games game,
        BindingResult bindingResult,
        ModelMap modelMap,
        @RequestParam(name = "genreId", required = false) Long genreId,
        @RequestParam(name = "page", defaultValue = "0") int page,
        @RequestParam(name = "size", defaultValue = "5") int size,
        @RequestParam(name = "files", required = false) MultipartFile[] files) throws IOException {

        if (genreId != null) {
            Genre genre = genreRepository.findById(genreId).orElse(null);
            game.setGenre(genre);
        }

        if (bindingResult.hasErrors()) {
            List<Genre> genres = gameService.getAllGenres();
            modelMap.addAttribute("genres", genres);
            modelMap.addAttribute("mode", game.getIdGame() == null ? "new" : "edit");
            modelMap.addAttribute("page", page);
            modelMap.addAttribute("size", size);
            return "formGame";
        }

        boolean isNew = (game.getIdGame() == null);
        if (isNew && game.getDateCreation() == null) {
            game.setDateCreation(new Date());
        }

        if (!isNew) {
            games existingGame = gameService.getGame(game.getIdGame());
            if (game.getDateCreation() == null) {
                game.setDateCreation(existingGame.getDateCreation());
            }
            game.setImagePath(existingGame.getImagePath());
        }

        games savedGame = gameService.saveGame(game);

        if (files != null) {
            for (MultipartFile file : files) {
                if (file != null && !file.isEmpty()) {
                    imageService.uplaodImageProd(file, savedGame.getIdGame());
                }
            }
        }

        int currentPage;
        if (isNew) {
            Page<games> prods = gameService.getAllGamesParPage(0, size);
            currentPage = prods.getTotalPages() > 0 ? prods.getTotalPages() - 1 : 0;
        } else {
            currentPage = page;
        }

        return "redirect:/ListeGames?page=" + currentPage + "&size=" + size;
    }

    @GetMapping("/supprimerGame")
    public String supprimerGame(
        @RequestParam("id") Long id,
        @RequestParam(name = "page", defaultValue = "0") int page,
        @RequestParam(name = "size", defaultValue = "5") int size) {

        gameService.deleteGameById(id);

        Page<games> remaining = gameService.getAllGamesParPage(page, size);
        if (page > 0 && remaining.isEmpty()) {
            page = page - 1;
        }

        return "redirect:/ListeGames?page=" + page + "&size=" + size;
    }

    @GetMapping("/modifierGame")
    public String editerGame(
        @RequestParam("id") Long id,
        @RequestParam(name = "page", defaultValue = "0") int page,
        @RequestParam(name = "size", defaultValue = "5") int size,
        ModelMap modelMap) {

        games i = gameService.getGame(id);
        List<Genre> genres = gameService.getAllGenres();

        modelMap.addAttribute("game", i);
        modelMap.addAttribute("mode", "edit");
        modelMap.addAttribute("genres", genres);
        modelMap.addAttribute("page", page);
        modelMap.addAttribute("size", size);

        return "formGame";
    }
}
