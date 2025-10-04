package com.example.productservice.entity;

import jakarta.persistence.*;
import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotBlank;

@Entity @Table(name="products")
public class Product {
    @Id @GeneratedValue(strategy=GenerationType.IDENTITY)
    private Long id;
    @NotBlank private String name;
    @Min(0) private double price;

    public Product(){}
    public Product(String name,double price){this.name=name;this.price=price;}
    public Long getId(){return id;}
    public String getName(){return name;}
    public void setName(String n){this.name=n;}
    public double getPrice(){return price;}
    public void setPrice(double p){this.price=p;}
}
