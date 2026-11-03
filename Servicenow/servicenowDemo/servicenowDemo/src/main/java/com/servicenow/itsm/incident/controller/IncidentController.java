package com.servicenow.itsm.incident.controller;

import com.servicenow.itsm.incident.dto.CreateIncidentRequest;
import com.servicenow.itsm.incident.dto.IncidentQueryCriteria;
import com.servicenow.itsm.incident.dto.IncidentResponse;
import com.servicenow.itsm.incident.dto.UpdateIncidentRequest;
import com.servicenow.itsm.incident.service.IncidentService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/v1/incidents")
public class IncidentController {

    private final IncidentService incidentService;

    public IncidentController(IncidentService incidentService) {
        this.incidentService = incidentService;
    }

    @PostMapping
    public ResponseEntity<IncidentResponse> createIncident(@Valid @RequestBody CreateIncidentRequest request) {
        IncidentResponse created = incidentService.createIncident(request);
        return ResponseEntity.status(HttpStatus.CREATED).body(created);
    }

    @GetMapping("/{id}")
    public ResponseEntity<IncidentResponse> getIncidentById(@PathVariable("id") String id) {
        IncidentResponse incident = incidentService.getIncidentById(id);
        return ResponseEntity.ok(incident);
    }

    @GetMapping
    public ResponseEntity<List<IncidentResponse>> queryIncidents(
            @RequestParam(value = "state", required = false) String state,
            @RequestParam(value = "priority", required = false) String priority,
            @RequestParam(value = "category", required = false) String category,
            @RequestParam(value = "assignment_group", required = false) String assignmentGroup,
            @RequestParam(value = "assigned_to", required = false) String assignedTo,
            @RequestParam(value = "limit", required = false, defaultValue = "10") Integer limit,
            @RequestParam(value = "offset", required = false, defaultValue = "0") Integer offset) {

        IncidentQueryCriteria criteria = new IncidentQueryCriteria();
        criteria.setState(state);
        criteria.setPriority(priority);
        criteria.setCategory(category);
        criteria.setAssignmentGroup(assignmentGroup);
        criteria.setAssignedTo(assignedTo);
        criteria.setLimit(limit);
        criteria.setOffset(offset);

        List<IncidentResponse> incidents = incidentService.queryIncidents(criteria);
        return ResponseEntity.ok(incidents);
    }

    @PatchMapping("/{id}")
    public ResponseEntity<IncidentResponse> updateIncident(
            @PathVariable("id") String id,
            @RequestBody UpdateIncidentRequest request) {
        IncidentResponse updated = incidentService.updateIncident(id, request);
        return ResponseEntity.ok(updated);
    }

    @PostMapping("/{id}/resolve")
    public ResponseEntity<IncidentResponse> resolveIncident(
            @PathVariable("id") String id,
            @RequestBody(required = false) Map<String, String> body) {
        String closeCode = body != null ? body.get("close_code") : null;
        String closeNotes = body != null ? body.get("close_notes") : null;
        IncidentResponse resolved = incidentService.resolveIncident(id, closeCode, closeNotes);
        return ResponseEntity.ok(resolved);
    }

    @PostMapping("/{id}/close")
    public ResponseEntity<IncidentResponse> closeIncident(
            @PathVariable("id") String id,
            @RequestBody(required = false) Map<String, String> body) {
        String closeNotes = body != null ? body.get("close_notes") : null;
        IncidentResponse closed = incidentService.closeIncident(id, closeNotes);
        return ResponseEntity.ok(closed);
    }
}
