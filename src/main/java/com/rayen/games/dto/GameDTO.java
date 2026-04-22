package com.rayen.games.dto;

import jakarta.validation.constraints.Max;
import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;

public class GameDTO {

    private Long idGame;

    @NotNull(message = "Le nom est obligatoire")
    @Size(min = 3, max = 20, message = "Le nom doit être entre 3 et 20 caractères")
    private String nomGame;

    @NotNull(message = "Le prix est obligatoire")
    @Min(value = 100, message = "Le prix doit être supérieur ou égal à 100")
    @Max(value = 50000, message = "Le prix doit être inférieur ou égal à 50000")
    private Double prixGame;

    private Long genreId;

    private String nomGenre;

    public GameDTO() {}

    public GameDTO(Long idGame, String nomGame,
                         Double prixGame, Long genreId, String nomGenre) {
        this.idGame = idGame;
        this.nomGame = nomGame;
        this.prixGame = prixGame;
        this.genreId = genreId;
        this.nomGenre = nomGenre;
    }

    public Long getIdGame() { return idGame; }
    public void setIdGame(Long idGame) { this.idGame = idGame; }

    public String getNomGame() { return nomGame; }
    public void setNomGame(String nomGame) { this.nomGame = nomGame; }

    public Double getPrixGame() { return prixGame; }
    public void setPrixGame(Double prixGame) { this.prixGame = prixGame; }

    public Long getGenreId() { return genreId; }
    public void setGenreId(Long genreId) { this.genreId = genreId; }

    public String getNomGenre() { return nomGenre; }
    public void setNomGenre(String nomGenre) { this.nomGenre = nomGenre; }

    @Override
    public String toString() {
        return "GameDTO [id=" + idGame
                + ", nom=" + nomGame
                + ", prix=" + prixGame
                + ", genreId=" + genreId
                + ", nomGenre=" + nomGenre + "]";
    }
}
