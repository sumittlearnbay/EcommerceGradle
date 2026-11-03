package com.servicenow.itsm.staging.service;

import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.servicenow.itsm.client.ServiceNowRestClient;
import com.servicenow.itsm.client.ServiceNowTableResponse;
import com.servicenow.itsm.config.ServiceNowProperties;
import com.servicenow.itsm.staging.dto.ImportSetBatchRequest;
import com.servicenow.itsm.staging.dto.ImportSetBatchResponse;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;

@Service
public class StagingServiceImpl implements StagingService {

    private static final Logger log = LoggerFactory.getLogger(StagingServiceImpl.class);

    private final ServiceNowRestClient restClient;
    private final ServiceNowProperties properties;
    private final ObjectMapper objectMapper;

    public StagingServiceImpl(ServiceNowRestClient restClient,
                              ServiceNowProperties properties,
                              ObjectMapper objectMapper) {
        this.restClient = restClient;
        this.properties = properties;
        this.objectMapper = objectMapper;
    }

    @Override
    public ImportSetBatchResponse processImportSetBatch(ImportSetBatchRequest request) {
        String stagingTable = request.getStagingTable();
        String importEndpoint = properties.getEndpoints().getOrDefault("import-set", "/api/now/import")
                + "/" + stagingTable;

        log.info("Processing Import Set batch of {} records into [{}]", request.getRecords().size(), stagingTable);

        List<Map<String, Object>> results = new ArrayList<>();
        int success = 0;
        int error = 0;

        for (Map<String, Object> record : request.getRecords()) {
            try {
                String responseJson = restClient.post(importEndpoint, record, String.class);
                ServiceNowTableResponse<Map<String, Object>> wrapper = objectMapper.readValue(
                        responseJson, new TypeReference<>() {}
                );
                results.add(wrapper.getResult());
                success++;
            } catch (Exception ex) {
                log.error("Failed to insert staging record into {}: {}", stagingTable, ex.getMessage());
                results.add(Map.of("error", ex.getMessage(), "record", record));
                error++;
            }
        }

        String overallStatus = (error == 0) ? "COMPLETED" : (success > 0 ? "PARTIAL_SUCCESS" : "FAILED");
        return new ImportSetBatchResponse(stagingTable, request.getRecords().size(), success, error, overallStatus, results);
    }
}
