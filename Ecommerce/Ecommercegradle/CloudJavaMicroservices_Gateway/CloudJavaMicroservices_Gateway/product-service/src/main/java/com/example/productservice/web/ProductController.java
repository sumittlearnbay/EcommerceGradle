package com.example.productservice.web;

import com.example.productservice.entity.Product;
import com.example.productservice.repository.ProductRepository;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/products")
public class ProductController {
    private final ProductRepository repo;
    public ProductController(ProductRepository repo){this.repo=repo;}

    @GetMapping public List<Product> all(){return repo.findAll();}
    @PostMapping public Product create(@Valid @RequestBody Product p){return repo.save(p);}
    @GetMapping("/{id}") public Product get(@PathVariable Long id){return repo.findById(id).orElseThrow();}
}
