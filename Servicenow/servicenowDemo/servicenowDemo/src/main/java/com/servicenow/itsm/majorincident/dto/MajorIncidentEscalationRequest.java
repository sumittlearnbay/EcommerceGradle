package com.servicenow.itsm.majorincident.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import jakarta.validation.constraints.NotBlank;

public class MajorIncidentEscalationRequest {

    @NotBlank(message = "incident_id is mandatory")
    @JsonProperty("incident_id")
    private String incidentId;

    @JsonProperty("business_impact")
    private String businessImpact;

    @JsonProperty("escalation_reason")
    private String escalationReason;

    @JsonProperty("war_room_url")
    private String warRoomUrl;

    @JsonProperty("incident_commander")
    private String incidentCommander;

    public String getIncidentId() {
        return incidentId;
    }

    public void setIncidentId(String incidentId) {
        this.incidentId = incidentId;
    }

    public String getBusinessImpact() {
        return businessImpact;
    }

    public void setBusinessImpact(String businessImpact) {
        this.businessImpact = businessImpact;
    }

    public String getEscalationReason() {
        return escalationReason;
    }

    public void setEscalationReason(String escalationReason) {
        this.escalationReason = escalationReason;
    }

    public String getWarRoomUrl() {
        return warRoomUrl;
    }

    public void setWarRoomUrl(String warRoomUrl) {
        this.warRoomUrl = warRoomUrl;
    }

    public String getIncidentCommander() {
        return incidentCommander;
    }

    public void setIncidentCommander(String incidentCommander) {
        this.incidentCommander = incidentCommander;
    }
}
