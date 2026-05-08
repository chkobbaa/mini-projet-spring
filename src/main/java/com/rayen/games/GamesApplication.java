package com.rayen.games;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.CommandLineRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;

import com.rayen.games.model.AppRole;
import com.rayen.games.model.AppUser;
import com.rayen.games.model.Genre;
import com.rayen.games.model.games;
import com.rayen.games.repos.AppRoleRepository;
import com.rayen.games.repos.AppUserRepository;
import com.rayen.games.repos.GenreRepository;
import com.rayen.games.service.gamesService;
import java.util.Date;

@SpringBootApplication
public class GamesApplication implements CommandLineRunner {

    @Autowired
    gamesService gameService;

    @Autowired
    GenreRepository genreRepository;

    @Autowired
    AppUserRepository appUserRepository;

    @Autowired
    AppRoleRepository appRoleRepository;

    @Autowired
    BCryptPasswordEncoder passwordEncoder;

    @Value("${app.seed-data:false}")
    private boolean seedData;

    public static void main(String[] args) {
        SpringApplication.run(GamesApplication.class, args);
    }

    @Override
    public void run(String... args) throws Exception {
        if (!seedData) {
            return;
        }

        if (genreRepository.count() == 0) {

            Genre action = genreRepository.save(
                new Genre(null, "Action", "Jeu d'Action", null));
            Genre sport = genreRepository.save(
                new Genre(null, "Sport", "Jeu de Sport", null));
            Genre rpg = genreRepository.save(
                new Genre(null, "RPG", "Jeu de RPG", null));

            gameService.saveGame(new games(null, "God of War", 1200.0, new Date(), action));
            gameService.saveGame(new games(null, "Final Fantasy", 5000.0, new Date(), rpg));
            gameService.saveGame(new games(null, "Zelda", 3000.0, new Date(), rpg));
            gameService.saveGame(new games(null, "FIFA 24", 2500.0, new Date(), sport));
            gameService.saveGame(new games(null, "NBA 2K24", 1800.0, new Date(), sport));
        }

        if (appRoleRepository.count() == 0) {

            AppRole roleAdmin = appRoleRepository.save(new AppRole("ADMIN"));
            AppRole roleUser = appRoleRepository.save(new AppRole("USER"));

            AppUser admin = new AppUser("manager", passwordEncoder.encode("gameworld"));
            admin.getRoles().add(roleAdmin);
            admin.getRoles().add(roleUser);
            appUserRepository.save(admin);

            AppUser user1 = new AppUser("player", passwordEncoder.encode("player123"));
            user1.getRoles().add(roleUser);
            appUserRepository.save(user1);
        }
    }
}
