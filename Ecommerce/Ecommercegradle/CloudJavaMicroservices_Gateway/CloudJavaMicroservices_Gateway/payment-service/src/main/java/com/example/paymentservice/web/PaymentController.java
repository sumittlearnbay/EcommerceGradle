package com.example.paymentservice.web;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/payments")
public class PaymentController {
    @PostMapping
    public ResponseEntity<?> pay(@RequestBody Map<String,Object> req){
        Object orderId = req.get("orderId");
        Object amount = req.get("amount");
        if(orderId==null || amount==null){
            return ResponseEntity.badRequest().body(Map.of("status","FAILED","reason","Invalid request"));
        }
        return ResponseEntity.ok(Map.of("status","SUCCESS","orderId", orderId, "transactionId","TXN-"+System.currentTimeMillis()));
    }
}
