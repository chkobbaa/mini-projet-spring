package com.rayen.games.model;

import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.ManyToOne;
import jakarta.validation.constraints.Max;
import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;

@Entity
public class games {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long idGame;

    @NotNull(message = "Le nom est obligatoire")
    @Size(min = 3, max = 20, message = "Le nom doit être entre 3 et 20 caractères")
    private String nomGame;

    @NotNull(message = "Le prix est obligatoire")
    @Min(value = 100, message = "Le prix doit être supérieur ou égal à 100")
    @Max(value = 50000, message = "Le prix doit être inférieur ou égal à 50000")
    private Double prixGame;

    @ManyToOne
    private Genre genre;

    public games() {}

    public games(Long idGame, String nomGame,
                       Double prixGame, Genre genre) {
        this.idGame = idGame;
        this.nomGame = nomGame;
        this.prixGame = prixGame;
        this.genre = genre;
    }

    public games(String nomGame,
                       Double prixGame, Genre genre) {
        this.nomGame = nomGame;
        this.prixGame = prixGame;
        this.genre = genre;
    }

    public Long getIdGame() { return idGame; }
    public void setIdGame(Long idGame) { this.idGame = idGame; }

    public String getNomGame() { return nomGame; }
    public void setNomGame(String nomGame) { this.nomGame = nomGame; }

    public Double getPrixGame() { return prixGame; }
    public void setPrixGame(Double prixGame) { this.prixGame = prixGame; }

    public Genre getGenre() { return genre; }
    public void setGenre(Genre genre) { this.genre = genre; }

    @Override
    public String toString() {
        return "Game [id=" + idGame
                + ", nom=" + nomGame
                + ", prix=" + prixGame
                + ", genre=" + (genre != null ?
                    genre.getNomGenre() : "null")
                + "]";
    }
}