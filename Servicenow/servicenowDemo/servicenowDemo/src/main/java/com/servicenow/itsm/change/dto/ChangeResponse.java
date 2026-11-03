package com.servicenow.itsm.change.dto;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonProperty;

@JsonIgnoreProperties(ignoreUnknown = true)
public class ChangeResponse {

    @JsonProperty("sys_id")
    private String sysId;

    @JsonProperty("number")
    private String number;

    @JsonProperty("short_description")
    private String shortDescription;

    @JsonProperty("description")
    private String description;

    @JsonProperty("type")
    private String type;

    @JsonProperty("state")
    private String state;

    @JsonProperty("phase")
    private String phase;

    @JsonProperty("phase_state")
    private String phaseState;

    @JsonProperty("risk")
    private String risk;

    @JsonProperty("impact")
    private String impact;

    @JsonProperty("priority")
    private String priority;

    @JsonProperty("approval")
    private String approval;

    @JsonProperty("assignment_group")
    private Object assignmentGroup;

    @JsonProperty("assigned_to")
    private Object assignedTo;

    public String getSysId() {
        return sysId;
    }

    public void setSysId(String sysId) {
        this.sysId = sysId;
    }

    public String getNumber() {
        return number;
    }

    public void setNumber(String number) {
        this.number = number;
    }

    public String getShortDescription() {
        return shortDescription;
    }

    public void setShortDescription(String shortDescription) {
        this.shortDescription = shortDescription;
    }

    public String getDescription() {
        return description;
    }

    public void setDescription(String description) {
        this.description = description;
    }

    public String getType() {
        return type;
    }

    public void setType(String type) {
        this.type = type;
    }

    public String getState() {
        return state;
    }

    public void setState(String state) {
        this.state = state;
    }

    public String getPhase() {
        return phase;
    }

    public void setPhase(String phase) {
        this.phase = phase;
    }

    public String getPhaseState() {
        return phaseState;
    }

    public void setPhaseState(String phaseState) {
        this.phaseState = phaseState;
    }

    public String getRisk() {
        return risk;
    }

    public void setRisk(String risk) {
        this.risk = risk;
    }

    public String getImpact() {
        return impact;
    }

    public void setImpact(String impact) {
        this.impact = impact;
    }

    public String getPriority() {
        return priority;
    }

    public void setPriority(String priority) {
        this.priority = priority;
    }

    public String getApproval() {
        return approval;
    }

    public void setApproval(String approval) {
        this.approval = approval;
    }

    public Object getAssignmentGroup() {
        return assignmentGroup;
    }

    public void setAssignmentGroup(Object assignmentGroup) {
        this.assignmentGroup = assignmentGroup;
    }

    public Object getAssignedTo() {
        return assignedTo;
    }

    public void setAssignedTo(Object assignedTo) {
        this.assignedTo = assignedTo;
    }
}
