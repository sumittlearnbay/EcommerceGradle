package com.example.userservice.web;

import com.example.userservice.entity.User;
import com.example.userservice.service.UserService;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/users")
public class UserController {
    private final UserService service;
    public UserController(UserService service){this.service=service;}

    @GetMapping public List<User> all(){return service.all();}
    @PostMapping public User create(@Valid @RequestBody User u){return service.create(u);}
    @GetMapping("/{id}") public User get(@PathVariable Long id){return service.get(id);}
}
