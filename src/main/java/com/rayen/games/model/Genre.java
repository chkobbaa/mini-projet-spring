package com.rayen.games.model;

import java.util.List;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.OneToMany;
import com.fasterxml.jackson.annotation.JsonIgnore;

@Entity
public class Genre {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long idGenre;
    private String nomGenre;
    private String descriptionGenre;

    @JsonIgnore
    @OneToMany(mappedBy = "genre")
    private List<games> gamesList;

    public Genre() {}

    public Genre(Long idGenre, String nomGenre,
                        String descriptionGenre, List<games> gamesList) {
        this.idGenre = idGenre;
        this.nomGenre = nomGenre;
        this.descriptionGenre = descriptionGenre;
        this.gamesList = gamesList;
    }

    public Long getIdGenre() { return idGenre; }
    public void setIdGenre(Long idGenre) { this.idGenre = idGenre; }

    public String getNomGenre() { return nomGenre; }
    public void setNomGenre(String nomGenre) { this.nomGenre = nomGenre; }

    public String getDescriptionGenre() { return descriptionGenre; }
    public void setDescriptionGenre(String descriptionGenre) {
        this.descriptionGenre = descriptionGenre;
    }

    public List<games> getGamesList() { return gamesList; }
    public void setGamesList(List<games> gamesList) {
        this.gamesList = gamesList;
    }

    @Override
    public String toString() {
        return "Genre [id=" + idGenre
                + ", nom=" + nomGenre
                + ", description=" + descriptionGenre
                + "]";
    }
}