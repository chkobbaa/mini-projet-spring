package com.rayen.games.controllers;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import com.rayen.games.model.Image;
import com.rayen.games.model.games;
import com.rayen.games.service.ImageService;
import com.rayen.games.service.gamesService;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.List;

@RestController
@RequestMapping("/api/image")
@CrossOrigin(origins = "*")
public class ImageRestController {

    @Autowired
    ImageService imageService;

    @Autowired
    gamesService gameService;

    @RequestMapping(value = "/uploadFS/{id}", method = RequestMethod.POST)
    public void uploadImageFS(@RequestParam("image") MultipartFile file, @PathVariable("id") Long id) throws IOException {
        games p = gameService.getGame(id);
        p.setImagePath(id + ".jpg");

        Files.write(Paths.get(System.getProperty("user.home") + "/images/" + p.getImagePath()), file.getBytes());
        gameService.updateGame(p);
    }

    @RequestMapping(value = "/loadfromFS/{id}", method = RequestMethod.GET)
    public ResponseEntity<byte[]> getImageFS(@PathVariable("id") Long id) throws IOException {
        return imageService.getFirstImageForGame(id);
    }

    @RequestMapping(value = "/upload", method = RequestMethod.POST)
    public Image uploadImage(@RequestParam("image") MultipartFile file) throws IOException {
        return imageService.uplaodImage(file);
    }

    @PostMapping(value = "/uplaodImageProd/{idProd}")
    public Image uploadMultiImages(@RequestParam("image") MultipartFile file, @PathVariable("idProd") Long idProd) throws IOException {
        return imageService.uplaodImageProd(file, idProd);
    }

    @RequestMapping(value = "/getImagesProd/{idProd}", method = RequestMethod.GET)
    public List<Image> getImagesProd(@PathVariable("idProd") Long idProd) throws IOException {
        return imageService.getImagesParProd(idProd);
    }

    @RequestMapping(value = "/get/info/{id}", method = RequestMethod.GET)
    public Image getImageDetails(@PathVariable("id") Long id) throws IOException {
        return imageService.getImageDetails(id);
    }

    @RequestMapping(value = "/load/{id}", method = RequestMethod.GET)
    public ResponseEntity<byte[]> getImage(@PathVariable("id") Long id) throws IOException {
        return imageService.getImage(id);
    }

    @RequestMapping(value = "/delete/{id}", method = RequestMethod.DELETE)
    public void deleteImage(@PathVariable("id") Long id) {
        imageService.deleteImage(id);
    }

    @RequestMapping(value = "/update", method = RequestMethod.PUT)
    public Image UpdateImage(@RequestParam("image") MultipartFile file) throws IOException {
        return imageService.uplaodImage(file);
    }
}
