package com.shopsphere.backend.config;

import com.shopsphere.backend.entity.Role;
import com.shopsphere.backend.entity.RoleName;
import com.shopsphere.backend.repository.RoleRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;

@Component
public class DataInitializer implements CommandLineRunner {

    @Autowired
    private RoleRepository roleRepository;

    @Override
    public void run(String... args) throws Exception {
        if (!roleRepository.findByName(RoleName.ROLE_CUSTOMER).isPresent()) {
            roleRepository.save(Role.builder().name(RoleName.ROLE_CUSTOMER).build());
        }
        if (!roleRepository.findByName(RoleName.ROLE_ADMIN).isPresent()) {
            roleRepository.save(Role.builder().name(RoleName.ROLE_ADMIN).build());
        }
    }
}
