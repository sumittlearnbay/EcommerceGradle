package com.servicenow.itsm.majorincident.service;

import com.servicenow.itsm.client.ServiceNowRestClient;
import com.servicenow.itsm.config.ServiceNowProperties;
import com.servicenow.itsm.incident.dto.IncidentQueryCriteria;
import com.servicenow.itsm.incident.dto.IncidentResponse;
import com.servicenow.itsm.incident.dto.UpdateIncidentRequest;
import com.servicenow.itsm.incident.service.IncidentService;
import com.servicenow.itsm.majorincident.dto.MajorIncidentEscalationRequest;
import com.servicenow.itsm.majorincident.dto.MajorIncidentResponse;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Service
public class MajorIncidentServiceImpl implements MajorIncidentService {

    private static final Logger log = LoggerFactory.getLogger(MajorIncidentServiceImpl.class);

    private final IncidentService incidentService;
    private final ServiceNowRestClient restClient;
    private final ServiceNowProperties properties;

    public MajorIncidentServiceImpl(IncidentService incidentService,
                                    ServiceNowRestClient restClient,
                                    ServiceNowProperties properties) {
        this.incidentService = incidentService;
        this.restClient = restClient;
        this.properties = properties;
    }

    @Override
    public MajorIncidentResponse escalateToMajorIncident(MajorIncidentEscalationRequest request) {
        log.warn("ESCALATING incident [{}] to P1 MAJOR INCIDENT. Reason: {}",
                request.getIncidentId(), request.getEscalationReason());

        // 1. Fetch current incident details
        IncidentResponse existing = incidentService.getIncidentById(request.getIncidentId());

        // 2. Build escalation update payload
        String warRoomNote = (request.getWarRoomUrl() != null)
                ? "\nWar Room Bridge: " + request.getWarRoomUrl() : "";
        String commanderNote = (request.getIncidentCommander() != null)
                ? "\nIncident Commander: " + request.getIncidentCommander() : "";

        String escalationLog = "[MAJOR INCIDENT ESCALATION]\n"
                + "Reason: " + request.getEscalationReason()
                + "\nBusiness Impact: " + request.getBusinessImpact()
                + warRoomNote + commanderNote;

        Map<String, Object> majorPayload = new HashMap<>();
        majorPayload.put("urgency", "1");
        majorPayload.put("impact", "1");
        majorPayload.put("priority", "1");
        majorPayload.put("major_incident_state", "accepted");
        majorPayload.put("work_notes", escalationLog);

        String endpoint = properties.getEndpoints().getOrDefault("incident", "/api/now/table/incident")
                + "/" + existing.getSysId();

        restClient.patch(endpoint, majorPayload, String.class);

        return new MajorIncidentResponse(
                existing.getSysId(),
                existing.getNumber(),
                "1",
                "accepted",
                request.getBusinessImpact(),
                request.getEscalationReason(),
                request.getWarRoomUrl()
        );
    }

    @Override
    public List<MajorIncidentResponse> getActiveMajorIncidents() {
        IncidentQueryCriteria criteria = new IncidentQueryCriteria();
        criteria.setPriority("1");
        criteria.setLimit(20);

        List<IncidentResponse> incidents = incidentService.queryIncidents(criteria);
        return incidents.stream()
                .map(inc -> new MajorIncidentResponse(
                        inc.getSysId(),
                        inc.getNumber(),
                        inc.getPriority(),
                        "accepted",
                        inc.getShortDescription(),
                        "P1 Priority",
                        null
                ))
                .toList();
    }

    @Override
    public MajorIncidentResponse demoteMajorIncident(String incidentSysId, String reason) {
        log.info("Demoting Major Incident sys_id [{}]", incidentSysId);
        IncidentResponse existing = incidentService.getIncidentById(incidentSysId);

        Map<String, Object> demotePayload = new HashMap<>();
        demotePayload.put("urgency", "2");
        demotePayload.put("impact", "2");
        demotePayload.put("major_incident_state", "canceled");
        demotePayload.put("work_notes", "[MAJOR INCIDENT CANCELLED]\nReason: " + reason);

        String endpoint = properties.getEndpoints().getOrDefault("incident", "/api/now/table/incident")
                + "/" + existing.getSysId();

        restClient.patch(endpoint, demotePayload, String.class);

        return new MajorIncidentResponse(
                existing.getSysId(),
                existing.getNumber(),
                "2",
                "canceled",
                "Demoted",
                reason,
                null
        );
    }
}
