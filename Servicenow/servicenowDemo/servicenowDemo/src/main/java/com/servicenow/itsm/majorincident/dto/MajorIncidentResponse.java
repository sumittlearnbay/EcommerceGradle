package com.servicenow.itsm.majorincident.dto;

import java.time.Instant;

public class MajorIncidentResponse {

    private String incidentSysId;
    private String incidentNumber;
    private String priority;
    private String majorIncidentState;
    private String businessImpact;
    private String escalationReason;
    private String warRoomUrl;
    private Instant escalatedAt = Instant.now();

    public MajorIncidentResponse() {
    }

    public MajorIncidentResponse(String incidentSysId, String incidentNumber, String priority,
                                 String majorIncidentState, String businessImpact,
                                 String escalationReason, String warRoomUrl) {
        this.incidentSysId = incidentSysId;
        this.incidentNumber = incidentNumber;
        this.priority = priority;
        this.majorIncidentState = majorIncidentState;
        this.businessImpact = businessImpact;
        this.escalationReason = escalationReason;
        this.warRoomUrl = warRoomUrl;
    }

    public String getIncidentSysId() {
        return incidentSysId;
    }

    public void setIncidentSysId(String incidentSysId) {
        this.incidentSysId = incidentSysId;
    }

    public String getIncidentNumber() {
        return incidentNumber;
    }

    public void setIncidentNumber(String incidentNumber) {
        this.incidentNumber = incidentNumber;
    }

    public String getPriority() {
        return priority;
    }

    public void setPriority(String priority) {
        this.priority = priority;
    }

    public String getMajorIncidentState() {
        return majorIncidentState;
    }

    public void setMajorIncidentState(String majorIncidentState) {
        this.majorIncidentState = majorIncidentState;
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

    public Instant getEscalatedAt() {
        return escalatedAt;
    }

    public void setEscalatedAt(Instant escalatedAt) {
        this.escalatedAt = escalatedAt;
    }
}
