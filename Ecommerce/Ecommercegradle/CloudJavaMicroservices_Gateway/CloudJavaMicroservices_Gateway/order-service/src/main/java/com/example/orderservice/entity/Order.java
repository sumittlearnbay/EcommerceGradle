package com.example.orderservice.entity;

import jakarta.persistence.*;
import jakarta.validation.constraints.NotNull;

@Entity @Table(name="orders")
public class Order {
    @Id @GeneratedValue(strategy=GenerationType.IDENTITY)
    private Long id;
    @NotNull private Long userId;
    @NotNull private Long productId;
    private int quantity=1;
    private String status="CREATED";

    public Order(){}
    public Order(Long userId,Long productId,int quantity){this.userId=userId;this.productId=productId;this.quantity=quantity;}
    public Long getId(){return id;}
    public Long getUserId(){return userId;}
    public void setUserId(Long v){this.userId=v;}
    public Long getProductId(){return productId;}
    public void setProductId(Long v){this.productId=v;}
    public int getQuantity(){return quantity;}
    public void setQuantity(int q){this.quantity=q;}
    public String getStatus(){return status;}
    public void setStatus(String s){this.status=s;}
}
