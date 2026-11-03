package com.servicenow.itsm.audit.dto;

import java.time.Instant;

public class AuditLogEntry {

    private String id;
    private Instant timestamp;
    private String action;
    private String entityType;
    private String entityId;
    private String status;
    private Integer httpStatusCode;
    private long durationMs;
    private String message;

    public AuditLogEntry() {
    }

    public AuditLogEntry(String id, Instant timestamp, String action, String entityType,
                         String entityId, String status, Integer httpStatusCode,
                         long durationMs, String message) {
        this.id = id;
        this.timestamp = timestamp;
        this.action = action;
        this.entityType = entityType;
        this.entityId = entityId;
        this.status = status;
        this.httpStatusCode = httpStatusCode;
        this.durationMs = durationMs;
        this.message = message;
    }

    public String getId() {
        return id;
    }

    public void setId(String id) {
        this.id = id;
    }

    public Instant getTimestamp() {
        return timestamp;
    }

    public void setTimestamp(Instant timestamp) {
        this.timestamp = timestamp;
    }

    public String getAction() {
        return action;
    }

    public void setAction(String action) {
        this.action = action;
    }

    public String getEntityType() {
        return entityType;
    }

    public void setEntityType(String entityType) {
        this.entityType = entityType;
    }

    public String getEntityId() {
        return entityId;
    }

    public void setEntityId(String entityId) {
        this.entityId = entityId;
    }

    public String getStatus() {
        return status;
    }

    public void setStatus(String status) {
        this.status = status;
    }

    public Integer getHttpStatusCode() {
        return httpStatusCode;
    }

    public void setHttpStatusCode(Integer httpStatusCode) {
        this.httpStatusCode = httpStatusCode;
    }

    public long getDurationMs() {
        return durationMs;
    }

    public void setDurationMs(long durationMs) {
        this.durationMs = durationMs;
    }

    public String getMessage() {
        return message;
    }

    public void setMessage(String message) {
        this.message = message;
    }
}
