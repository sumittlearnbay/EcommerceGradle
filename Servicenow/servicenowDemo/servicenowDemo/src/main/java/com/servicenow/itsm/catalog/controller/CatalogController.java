package com.servicenow.itsm.catalog.controller;

import com.servicenow.itsm.catalog.dto.CatalogOrderRequest;
import com.servicenow.itsm.catalog.dto.CatalogOrderResponse;
import com.servicenow.itsm.catalog.service.CatalogService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/v1/catalog")
public class CatalogController {

    private final CatalogService catalogService;

    public CatalogController(CatalogService catalogService) {
        this.catalogService = catalogService;
    }

    @PostMapping("/order")
    public ResponseEntity<CatalogOrderResponse> orderCatalogItem(@Valid @RequestBody CatalogOrderRequest request) {
        CatalogOrderResponse response = catalogService.orderCatalogItem(request);
        return ResponseEntity.status(HttpStatus.CREATED).body(response);
    }

    @GetMapping("/requests/{id}")
    public ResponseEntity<CatalogOrderResponse> getRequestedItemStatus(@PathVariable("id") String id) {
        CatalogOrderResponse response = catalogService.getRequestedItemStatus(id);
        return ResponseEntity.ok(response);
    }
}
