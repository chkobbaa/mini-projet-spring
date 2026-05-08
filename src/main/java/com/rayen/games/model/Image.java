package com.rayen.games.model;

import jakarta.persistence.Basic;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.FetchType;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.Lob;
import jakarta.persistence.ManyToOne;

import com.fasterxml.jackson.annotation.JsonIgnore;

@Entity
public class Image {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long idImage;
    private String name;
    private String type;

    @Basic(fetch = FetchType.LAZY)
    @Column(name = "IMAGE", length = 4048576)
    @Lob
    private byte[] image;

    @ManyToOne
    @JoinColumn(name = "GAME_ID")
    @JsonIgnore
    private games game;

    public Image() {}

    public Image(Long idImage, String name, String type, byte[] image, games game) {
        this.idImage = idImage;
        this.name = name;
        this.type = type;
        this.image = image;
        this.game = game;
    }

    public Long getIdImage() { return idImage; }
    public void setIdImage(Long idImage) { this.idImage = idImage; }

    public String getName() { return name; }
    public void setName(String name) { this.name = name; }

    public String getType() { return type; }
    public void setType(String type) { this.type = type; }

    public byte[] getImage() { return image; }
    public void setImage(byte[] image) { this.image = image; }

    public games getGame() { return game; }
    public void setGame(games game) { this.game = game; }

    public static ImageBuilder builder() {
        return new ImageBuilder();
    }

    public static class ImageBuilder {
        private Long idImage;
        private String name;
        private String type;
        private byte[] image;
        private games game;

        public ImageBuilder idImage(Long idImage) { this.idImage = idImage; return this; }
        public ImageBuilder name(String name) { this.name = name; return this; }
        public ImageBuilder type(String type) { this.type = type; return this; }
        public ImageBuilder image(byte[] image) { this.image = image; return this; }
        public ImageBuilder game(games game) { this.game = game; return this; }

        public Image build() {
            return new Image(idImage, name, type, image, game);
        }
    }
}
