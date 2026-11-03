package com.servicenow.itsm.audit.service;

import com.servicenow.itsm.audit.dto.AuditLogEntry;

import java.util.List;
import java.util.Map;

public interface AuditService {

    void recordAudit(String action, String entityType, String entityId, String status,
                     Integer httpStatusCode, long durationMs, String message);

    List<AuditLogEntry> getRecentLogs(int limit);

    Map<String, Object> getAuditStatistics();
}
