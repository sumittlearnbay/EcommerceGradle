package com.servicenow.itsm.audit.service;

import com.servicenow.itsm.audit.dto.AuditLogEntry;
import org.springframework.stereotype.Service;

import java.time.Instant;
import java.util.*;
import java.util.concurrent.ConcurrentLinkedDeque;
import java.util.concurrent.atomic.AtomicLong;

@Service
public class AuditServiceImpl implements AuditService {

    private static final int MAX_BUFFER_SIZE = 1000;
    private final Deque<AuditLogEntry> auditBuffer = new ConcurrentLinkedDeque<>();

    private final AtomicLong totalOperations = new AtomicLong(0);
    private final AtomicLong successfulOperations = new AtomicLong(0);
    private final AtomicLong failedOperations = new AtomicLong(0);

    @Override
    public void recordAudit(String action, String entityType, String entityId, String status,
                            Integer httpStatusCode, long durationMs, String message) {
        String id = UUID.randomUUID().toString();
        AuditLogEntry entry = new AuditLogEntry(
                id, Instant.now(), action, entityType, entityId, status, httpStatusCode, durationMs, message
        );

        auditBuffer.addFirst(entry);
        while (auditBuffer.size() > MAX_BUFFER_SIZE) {
            auditBuffer.removeLast();
        }

        totalOperations.incrementAndGet();
        if ("SUCCESS".equalsIgnoreCase(status)) {
            successfulOperations.incrementAndGet();
        } else {
            failedOperations.incrementAndGet();
        }
    }

    @Override
    public List<AuditLogEntry> getRecentLogs(int limit) {
        int max = (limit > 0) ? Math.min(limit, 100) : 20;
        return auditBuffer.stream().limit(max).toList();
    }

    @Override
    public Map<String, Object> getAuditStatistics() {
        long total = totalOperations.get();
        long success = successfulOperations.get();
        long failed = failedOperations.get();
        double successRate = (total > 0) ? ((double) success / total) * 100.0 : 100.0;

        Map<String, Object> stats = new HashMap<>();
        stats.put("totalOperations", total);
        stats.put("successfulOperations", success);
        stats.put("failedOperations", failed);
        stats.put("successRatePercent", Math.round(successRate * 100.0) / 100.0);
        stats.put("bufferedEntries", auditBuffer.size());
        return stats;
    }
}
