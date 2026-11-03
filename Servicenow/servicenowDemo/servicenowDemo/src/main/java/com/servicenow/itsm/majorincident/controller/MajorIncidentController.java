package com.servicenow.itsm.majorincident.controller;

import com.servicenow.itsm.majorincident.dto.MajorIncidentEscalationRequest;
import com.servicenow.itsm.majorincident.dto.MajorIncidentResponse;
import com.servicenow.itsm.majorincident.service.MajorIncidentService;
import jakarta.validation.Valid;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/v1/major-incidents")
public class MajorIncidentController {

    private final MajorIncidentService majorIncidentService;

    public MajorIncidentController(MajorIncidentService majorIncidentService) {
        this.majorIncidentService = majorIncidentService;
    }

    @PostMapping("/escalate")
    public ResponseEntity<MajorIncidentResponse> escalateToMajorIncident(
            @Valid @RequestBody MajorIncidentEscalationRequest request) {
        MajorIncidentResponse response = majorIncidentService.escalateToMajorIncident(request);
        return ResponseEntity.ok(response);
    }

    @GetMapping
    public ResponseEntity<List<MajorIncidentResponse>> getActiveMajorIncidents() {
        List<MajorIncidentResponse> list = majorIncidentService.getActiveMajorIncidents();
        return ResponseEntity.ok(list);
    }

    @PostMapping("/{id}/demote")
    public ResponseEntity<MajorIncidentResponse> demoteMajorIncident(
            @PathVariable("id") String id,
            @RequestBody(required = false) Map<String, String> body) {
        String reason = body != null ? body.getOrDefault("reason", "Severity re-evaluated") : "Severity re-evaluated";
        MajorIncidentResponse response = majorIncidentService.demoteMajorIncident(id, reason);
        return ResponseEntity.ok(response);
    }
}
