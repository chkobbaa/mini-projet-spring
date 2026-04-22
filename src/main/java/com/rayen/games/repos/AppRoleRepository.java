package com.rayen.games.repos;

import org.springframework.data.jpa.repository.JpaRepository;
import com.rayen.games.model.AppRole;

public interface AppRoleRepository extends JpaRepository<AppRole, Long> {

    AppRole findByRoleName(String roleName);
}
