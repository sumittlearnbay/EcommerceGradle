package com.example.orderservice.service;

import com.example.orderservice.client.ProductClient;
import com.example.orderservice.client.UserClient;
import com.example.orderservice.entity.Order;
import com.example.orderservice.repository.OrderRepository;
import org.springframework.stereotype.Service;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Service
public class OrderService {
    private final OrderRepository repo;
    private final UserClient userClient;
    private final ProductClient productClient;

    public OrderService(OrderRepository repo, UserClient userClient, ProductClient productClient){
        this.repo = repo; this.userClient = userClient; this.productClient = productClient;
    }

    public List<Order> all(){return repo.findAll();}
    public Order create(Order o){ return repo.save(o); }
    public Order get(Long id){return repo.findById(id).orElseThrow(()->new IllegalArgumentException("Order not found"));}
    public Order updateStatus(Long id,String status){ Order o=get(id); o.setStatus(status); return repo.save(o);}

    public Map<String,Object> getOrderDetails(Long id){
        Order o = get(id);
        Map<String,Object> user = userClient.getUser(o.getUserId());
        Map<String,Object> product = productClient.getProduct(o.getProductId());
        Map<String,Object> result = new HashMap<>();
        result.put("order", o);
        result.put("user", user);
        result.put("product", product);
        return result;
    }
}
