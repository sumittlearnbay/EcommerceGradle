package com.example.orderservice.web;

import com.example.orderservice.entity.Order;
import com.example.orderservice.service.OrderService;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/orders")
public class OrderController {
    private final OrderService service;
    public OrderController(OrderService service){this.service=service;}

    @GetMapping public List<Order> all(){return service.all();}
    @PostMapping public Order create(@Valid @RequestBody Order o){return service.create(o);}
    @GetMapping("/{id}") public Order get(@PathVariable Long id){return service.get(id);}
    @PatchMapping("/{id}/status/{status}") public Order setStatus(@PathVariable Long id,@PathVariable String status){return service.updateStatus(id,status);}
    @GetMapping("/{id}/details") public Map<String,Object> details(@PathVariable Long id){return service.getOrderDetails(id);}
}
