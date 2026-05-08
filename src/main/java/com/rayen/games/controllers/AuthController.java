package com.rayen.games.controllers;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.security.authentication.AuthenticationManager;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.Authentication;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import com.rayen.games.model.AppUser;
import com.rayen.games.model.AppRole;
import com.rayen.games.repos.AppUserRepository;
import com.rayen.games.repos.AppRoleRepository;
import com.rayen.games.service.EmailService;
import com.rayen.games.security.SecParams;

import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.SignatureAlgorithm;

import java.util.Date;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.stream.Collectors;

@RestController
public class AuthController {

    @Autowired
    private AuthenticationManager authenticationManager;

    @Autowired
    private AppUserRepository userRepository;

    @Autowired
    private AppRoleRepository roleRepository;

    @Autowired
    private BCryptPasswordEncoder bCryptPasswordEncoder;

    @Autowired
    private EmailService emailService;

    @PostMapping("/api/login")
    public ResponseEntity<?> authenticateUser(@RequestBody Map<String, String> loginRequest) {
        try {
            Authentication authentication = authenticationManager.authenticate(
                    new UsernamePasswordAuthenticationToken(
                            loginRequest.get("username"),
                            loginRequest.get("password")
                    )
            );

            org.springframework.security.core.userdetails.User user = (org.springframework.security.core.userdetails.User) authentication.getPrincipal();

            List<String> roles = user.getAuthorities().stream()
                    .map(item -> item.getAuthority())
                    .collect(Collectors.toList());

            String jwt = Jwts.builder()
                    .setSubject(user.getUsername())
                    .claim("roles", roles)
                    .setIssuedAt(new Date())
                    .setExpiration(new Date(System.currentTimeMillis() + SecParams.EXP_TIME))
                    .signWith(io.jsonwebtoken.security.Keys.hmacShaKeyFor(SecParams.SECRET.getBytes()))
                    .compact();

            Map<String, String> response = new HashMap<>();
            response.put("token", SecParams.PREFIX + jwt);

            return ResponseEntity.ok(response);
        } catch (Exception e) {
            System.out.println("Authentication failed for user: " + loginRequest.get("username"));
            e.printStackTrace();
            return ResponseEntity.status(401).body(Map.of("error", "Login ou mot de passe errones ou compte inactif"));
        }
    }

    @PostMapping("/api/register")
    public ResponseEntity<?> registerUser(@RequestBody AppUser user) {
        AppUser existingUser = userRepository.findByUsername(user.getUsername());
        if (existingUser != null) {
            return ResponseEntity.badRequest().body(Map.of("errorCode", "USER_EMAIL_ALREADY_EXISTS"));
        }

        user.setPassword(bCryptPasswordEncoder.encode(user.getPassword()));
        user.setEnabled(false);
        user.setVerificationCode(UUID.randomUUID().toString());

        AppRole defaultRole = roleRepository.findByRoleName("USER");
        if (defaultRole != null) {
            user.getRoles().add(defaultRole);
        }

        userRepository.save(user);

        String subject = "Confirmation d'inscription";
        String text = "Veuillez confirmer votre email en cliquant sur le lien: "
                + "http://localhost:4200/verifEmail?code=" + user.getVerificationCode();
        emailService.sendEmail(user.getEmail() != null ? user.getEmail() : "test@gmail.com", subject, text);

        return ResponseEntity.ok(user);
    }

    @GetMapping("/api/verifyEmail/{code}")
    public ResponseEntity<?> verifyEmail(@PathVariable String code) {
        AppUser user = userRepository.findByVerificationCode(code);
        if (user == null) {
            return ResponseEntity.badRequest().body(Map.of("error", "Invalid verification code"));
        }

        user.setEnabled(true);
        user.setVerificationCode(null);
        userRepository.save(user);

        return ResponseEntity.ok(user);
    }
}
