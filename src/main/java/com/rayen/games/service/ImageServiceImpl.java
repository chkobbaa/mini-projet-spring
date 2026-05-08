package com.rayen.games.service;

import java.io.IOException;
import java.util.List;
import java.util.Optional;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

import com.rayen.games.model.Image;
import com.rayen.games.model.games;
import com.rayen.games.repos.ImageRepository;
import com.rayen.games.repos.gamesRepository;

@Service
public class ImageServiceImpl implements ImageService {

    @Autowired
    ImageRepository imageRepository;

    @Autowired
    gamesService gameService;
    
    @Autowired
    gamesRepository gameRepository;

    @Override
    public Image uplaodImage(MultipartFile file) throws IOException {
        return imageRepository.save(Image.builder()
                .name(file.getOriginalFilename())
                .type(file.getContentType())
                .image(file.getBytes()).build());
    }

    @Override
    public Image getImageDetails(Long id) throws IOException {
        final Optional<Image> dbImage = imageRepository.findById(id);
        return Image.builder()
                .idImage(dbImage.get().getIdImage())
                .name(dbImage.get().getName())
                .type(dbImage.get().getType())
                .image(dbImage.get().getImage()).build();
    }

    @Override
    public ResponseEntity<byte[]> getImage(Long id) throws IOException {
        final Optional<Image> dbImage = imageRepository.findById(id);
        return ResponseEntity
                .ok()
                .contentType(MediaType.valueOf(dbImage.get().getType()))
                .body(dbImage.get().getImage());
    }

    @Override
    public ResponseEntity<byte[]> getFirstImageForGame(Long gameId) throws IOException {
        Optional<Image> firstImage = imageRepository.findFirstByGameIdGameOrderByIdImageAsc(gameId);

        if (firstImage.isPresent()) {
            String type = firstImage.get().getType() != null
                    ? firstImage.get().getType()
                    : MediaType.APPLICATION_OCTET_STREAM_VALUE;

            return ResponseEntity
                    .ok()
                    .contentType(MediaType.parseMediaType(type))
                    .body(firstImage.get().getImage());
        }

        games game = gameRepository.findById(gameId).orElse(null);
        if (game != null && game.getImagePath() != null && !game.getImagePath().isBlank()) {
            return ResponseEntity
                    .ok()
                    .contentType(MediaType.IMAGE_JPEG)
                    .body(java.nio.file.Files.readAllBytes(
                            java.nio.file.Paths.get(System.getProperty("user.home") + "/images/" + game.getImagePath())));
        }

        return ResponseEntity.status(HttpStatus.NOT_FOUND).build();
    }

    @Override
    public void deleteImage(Long id) {
        imageRepository.deleteById(id);
    }

    @Override
    public Image uplaodImageProd(MultipartFile file, Long idProd) throws IOException {
        games p = gameRepository.findById(idProd).orElseThrow();
        return imageRepository.save(Image.builder()
                .name(file.getOriginalFilename())
                .type(file.getContentType())
                .image(file.getBytes())
                .game(p).build());
    }

    @Override
    public List<Image> getImagesParProd(Long prodId) {
        return imageRepository.findByGameIdGameOrderByIdImageAsc(prodId);
    }
}
