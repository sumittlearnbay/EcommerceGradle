package com.servicenow.itsm.change.controller;

import com.servicenow.itsm.change.dto.ChangeResponse;
import com.servicenow.itsm.change.dto.CreateChangeRequest;
import com.servicenow.itsm.change.service.ChangeService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/v1/changes")
public class ChangeController {

    private final ChangeService changeService;

    public ChangeController(ChangeService changeService) {
        this.changeService = changeService;
    }

    @PostMapping
    public ResponseEntity<ChangeResponse> createChange(@Valid @RequestBody CreateChangeRequest request) {
        ChangeResponse change = changeService.createChange(request);
        return ResponseEntity.status(HttpStatus.CREATED).body(change);
    }

    @GetMapping("/{id}")
    public ResponseEntity<ChangeResponse> getChangeById(@PathVariable("id") String id) {
        ChangeResponse change = changeService.getChangeById(id);
        return ResponseEntity.ok(change);
    }

    @GetMapping
    public ResponseEntity<List<ChangeResponse>> queryChanges(
            @RequestParam(value = "type", required = false) String type,
            @RequestParam(value = "state", required = false) String state,
            @RequestParam(value = "limit", required = false, defaultValue = "10") int limit) {
        List<ChangeResponse> changes = changeService.queryChanges(type, state, limit);
        return ResponseEntity.ok(changes);
    }

    @PatchMapping("/{id}")
    public ResponseEntity<ChangeResponse> updateChange(
            @PathVariable("id") String id,
            @RequestBody Map<String, Object> updates) {
        ChangeResponse updated = changeService.updateChange(id, updates);
        return ResponseEntity.ok(updated);
    }
}
