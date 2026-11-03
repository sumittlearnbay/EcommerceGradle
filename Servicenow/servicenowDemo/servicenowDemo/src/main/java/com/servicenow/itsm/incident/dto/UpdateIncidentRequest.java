package com.servicenow.itsm.incident.dto;

import com.fasterxml.jackson.annotation.JsonInclude;
import com.fasterxml.jackson.annotation.JsonProperty;

@JsonInclude(JsonInclude.Include.NON_NULL)
public class UpdateIncidentRequest {

    @JsonProperty("state")
    private String state; // 1-New, 2-In Progress, 3-On Hold, 6-Resolved, 7-Closed, 8-Canceled

    @JsonProperty("hold_reason")
    private String holdReason;

    @JsonProperty("urgency")
    private String urgency;

    @JsonProperty("impact")
    private String impact;

    @JsonProperty("assigned_to")
    private String assignedTo;

    @JsonProperty("assignment_group")
    private String assignmentGroup;

    @JsonProperty("work_notes")
    private String workNotes;

    @JsonProperty("comments")
    private String comments;

    @JsonProperty("close_code")
    private String closeCode;

    @JsonProperty("close_notes")
    private String closeNotes;

    public String getState() {
        return state;
    }

    public void setState(String state) {
        this.state = state;
    }

    public String getHoldReason() {
        return holdReason;
    }

    public void setHoldReason(String holdReason) {
        this.holdReason = holdReason;
    }

    public String getUrgency() {
        return urgency;
    }

    public void setUrgency(String urgency) {
        this.urgency = urgency;
    }

    public String getImpact() {
        return impact;
    }

    public void setImpact(String impact) {
        this.impact = impact;
    }

    public String getAssignedTo() {
        return assignedTo;
    }

    public void setAssignedTo(String assignedTo) {
        this.assignedTo = assignedTo;
    }

    public String getAssignmentGroup() {
        return assignmentGroup;
    }

    public void setAssignmentGroup(String assignmentGroup) {
        this.assignmentGroup = assignmentGroup;
    }

    public String getWorkNotes() {
        return workNotes;
    }

    public void setWorkNotes(String workNotes) {
        this.workNotes = workNotes;
    }

    public String getComments() {
        return comments;
    }

    public void setComments(String comments) {
        this.comments = comments;
    }

    public String getCloseCode() {
        return closeCode;
    }

    public void setCloseCode(String closeCode) {
        this.closeCode = closeCode;
    }

    public String getCloseNotes() {
        return closeNotes;
    }

    public void setCloseNotes(String closeNotes) {
        this.closeNotes = closeNotes;
    }
}
