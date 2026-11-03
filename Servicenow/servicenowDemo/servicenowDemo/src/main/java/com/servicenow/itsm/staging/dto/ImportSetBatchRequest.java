package com.servicenow.itsm.staging.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotEmpty;

import java.util.List;
import java.util.Map;

public class ImportSetBatchRequest {

    @NotBlank(message = "staging_table is mandatory")
    @JsonProperty("staging_table")
    private String stagingTable;

    @NotEmpty(message = "records list cannot be empty")
    @JsonProperty("records")
    private List<Map<String, Object>> records;

    public String getStagingTable() {
        return stagingTable;
    }

    public void setStagingTable(String stagingTable) {
        this.stagingTable = stagingTable;
    }

    public List<Map<String, Object>> getRecords() {
        return records;
    }

    public void setRecords(List<Map<String, Object>> records) {
        this.records = records;
    }
}
