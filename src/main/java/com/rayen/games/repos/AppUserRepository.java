package com.rayen.games.repos;

import org.springframework.data.jpa.repository.JpaRepository;
import com.rayen.games.model.AppUser;

public interface AppUserRepository extends JpaRepository<AppUser, Long> {

    AppUser findByUsername(String username);
    AppUser findByVerificationCode(String code);
}
