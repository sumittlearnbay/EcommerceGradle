package com.example.userservice.service;

import com.example.userservice.entity.User;
import com.example.userservice.repository.UserRepository;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class UserService {
    private final UserRepository repo;
    public UserService(UserRepository repo){this.repo=repo;}
    public List<User> all(){return repo.findAll();}
    public User create(User u){return repo.save(u);}
    public User get(Long id){return repo.findById(id).orElseThrow(()->new IllegalArgumentException("User not found"));}
}
