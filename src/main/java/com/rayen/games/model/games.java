package com.rayen.games.model;

import java.util.ArrayList;
import java.util.Date;
import java.util.List;

import org.springframework.format.annotation.DateTimeFormat;

import jakarta.persistence.CascadeType;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.OneToMany;
import jakarta.persistence.OrderBy;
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
    @Size(min = 3, max = 20, message = "Le nom doit etre entre 3 et 20 caracteres")
    private String nomGame;

    @NotNull(message = "Le prix est obligatoire")
    @Min(value = 100, message = "Le prix doit etre superieur ou egal a 100")
    @Max(value = 50000, message = "Le prix doit etre inferieur ou egal a 50000")
    private Double prixGame;

    @DateTimeFormat(pattern = "yyyy-MM-dd")
    private Date dateCreation;

    @ManyToOne
    private Genre genre;

    @OneToMany(mappedBy = "game", cascade = CascadeType.ALL, orphanRemoval = true)
    @OrderBy("idImage ASC")
    private List<Image> images = new ArrayList<>();

    private String imagePath;

    public games() {}

    public games(Long idGame, String nomGame,
                       Double prixGame, Date dateCreation, Genre genre) {
        this.idGame = idGame;
        this.nomGame = nomGame;
        this.prixGame = prixGame;
        this.dateCreation = dateCreation;
        this.genre = genre;
    }

    public games(String nomGame,
                       Double prixGame, Date dateCreation, Genre genre) {
        this.nomGame = nomGame;
        this.prixGame = prixGame;
        this.dateCreation = dateCreation;
        this.genre = genre;
    }

    public Long getIdGame() { return idGame; }
    public void setIdGame(Long idGame) { this.idGame = idGame; }

    public String getNomGame() { return nomGame; }
    public void setNomGame(String nomGame) { this.nomGame = nomGame; }

    public Double getPrixGame() { return prixGame; }
    public void setPrixGame(Double prixGame) { this.prixGame = prixGame; }

    public Date getDateCreation() { return dateCreation; }
    public void setDateCreation(Date dateCreation) { this.dateCreation = dateCreation; }

    public Genre getGenre() { return genre; }
    public void setGenre(Genre genre) { this.genre = genre; }

    public List<Image> getImages() { return images; }
    public void setImages(List<Image> images) { this.images = images; }

    public String getImagePath() { return imagePath; }
    public void setImagePath(String imagePath) { this.imagePath = imagePath; }

    @Override
    public String toString() {
        return "Game [id=" + idGame
                + ", nom=" + nomGame
                + ", prix=" + prixGame
                + ", dateCreation=" + dateCreation
                + ", genre=" + (genre != null ?
                    genre.getNomGenre() : "null")
                + "]";
    }
}
