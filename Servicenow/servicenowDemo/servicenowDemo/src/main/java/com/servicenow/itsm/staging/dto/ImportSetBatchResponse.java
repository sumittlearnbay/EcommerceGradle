package com.servicenow.itsm.staging.dto;

import java.time.Instant;
import java.util.List;
import java.util.Map;

public class ImportSetBatchResponse {

    private String stagingTable;
    private int totalSubmitted;
    private int successCount;
    private int errorCount;
    private String status;
    private List<Map<String, Object>> importResults;
    private Instant processedAt = Instant.now();

    public ImportSetBatchResponse() {
    }

    public ImportSetBatchResponse(String stagingTable, int totalSubmitted, int successCount,
                                  int errorCount, String status, List<Map<String, Object>> importResults) {
        this.stagingTable = stagingTable;
        this.totalSubmitted = totalSubmitted;
        this.successCount = successCount;
        this.errorCount = errorCount;
        this.status = status;
        this.importResults = importResults;
    }

    public String getStagingTable() {
        return stagingTable;
    }

    public void setStagingTable(String stagingTable) {
        this.stagingTable = stagingTable;
    }

    public int getTotalSubmitted() {
        return totalSubmitted;
    }

    public void setTotalSubmitted(int totalSubmitted) {
        this.totalSubmitted = totalSubmitted;
    }

    public int getSuccessCount() {
        return successCount;
    }

    public void setSuccessCount(int successCount) {
        this.successCount = successCount;
    }

    public int getErrorCount() {
        return errorCount;
    }

    public void setErrorCount(int errorCount) {
        this.errorCount = errorCount;
    }

    public String getStatus() {
        return status;
    }

    public void setStatus(String status) {
        this.status = status;
    }

    public List<Map<String, Object>> getImportResults() {
        return importResults;
    }

    public void setImportResults(List<Map<String, Object>> importResults) {
        this.importResults = importResults;
    }

    public Instant getProcessedAt() {
        return processedAt;
    }

    public void setProcessedAt(Instant processedAt) {
        this.processedAt = processedAt;
    }
}
