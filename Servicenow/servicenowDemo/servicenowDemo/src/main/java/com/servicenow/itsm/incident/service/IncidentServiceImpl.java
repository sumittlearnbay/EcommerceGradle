package com.servicenow.itsm.incident.service;

import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.servicenow.itsm.client.ServiceNowRestClient;
import com.servicenow.itsm.client.ServiceNowTableResponse;
import com.servicenow.itsm.config.ServiceNowProperties;
import com.servicenow.itsm.exception.ServiceNowApiException;
import com.servicenow.itsm.incident.dto.CreateIncidentRequest;
import com.servicenow.itsm.incident.dto.IncidentQueryCriteria;
import com.servicenow.itsm.incident.dto.IncidentResponse;
import com.servicenow.itsm.incident.dto.UpdateIncidentRequest;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;
import org.springframework.util.StringUtils;

import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.Map;

@Service
public class IncidentServiceImpl implements IncidentService {

    private static final Logger log = LoggerFactory.getLogger(IncidentServiceImpl.class);

    private final ServiceNowRestClient restClient;
    private final ServiceNowProperties properties;
    private final ObjectMapper objectMapper;

    public IncidentServiceImpl(ServiceNowRestClient restClient,
                               ServiceNowProperties properties,
                               ObjectMapper objectMapper) {
        this.restClient = restClient;
        this.properties = properties;
        this.objectMapper = objectMapper;
    }

    private String getIncidentEndpoint() {
        return properties.getEndpoints().getOrDefault("incident", "/api/now/table/incident");
    }

    @Override
    public IncidentResponse createIncident(CreateIncidentRequest request) {
        log.info("Creating incident in ServiceNow with short_description: {}", request.getShortDescription());
        String endpoint = getIncidentEndpoint();
        String jsonResponse = restClient.post(endpoint, request, String.class);
        return extractSingleResult(jsonResponse);
    }

    @Override
    public IncidentResponse getIncidentById(String sysIdOrNumber) {
        if (!StringUtils.hasText(sysIdOrNumber)) {
            throw new IllegalArgumentException("Incident sys_id or number cannot be empty");
        }

        // If it starts with INC, query by number
        if (sysIdOrNumber.toUpperCase().startsWith("INC")) {
            log.info("Searching incident by number: {}", sysIdOrNumber);
            String encodedQuery = URLEncoder.encode("number=" + sysIdOrNumber, StandardCharsets.UTF_8);
            String endpoint = getIncidentEndpoint() + "?sysparm_query=" + encodedQuery + "&sysparm_limit=1";
            String jsonResponse = restClient.get(endpoint, String.class);
            List<IncidentResponse> list = extractListResult(jsonResponse);
            if (list.isEmpty()) {
                throw new ServiceNowApiException("Incident not found with number: " + sysIdOrNumber);
            }
            return list.getFirst();
        } else {
            log.info("Fetching incident by sys_id: {}", sysIdOrNumber);
            String endpoint = getIncidentEndpoint() + "/" + sysIdOrNumber;
            String jsonResponse = restClient.get(endpoint, String.class);
            return extractSingleResult(jsonResponse);
        }
    }

    @Override
    public List<IncidentResponse> queryIncidents(IncidentQueryCriteria criteria) {
        StringBuilder url = new StringBuilder(getIncidentEndpoint()).append("?");
        String encodedQuery = criteria.buildEncodedQuery();
        if (StringUtils.hasText(encodedQuery)) {
            url.append("sysparm_query=").append(URLEncoder.encode(encodedQuery, StandardCharsets.UTF_8)).append("&");
        }
        url.append("sysparm_limit=").append(criteria.getLimit()).append("&");
        url.append("sysparm_offset=").append(criteria.getOffset());

        log.info("Querying incidents with URL: {}", url);
        String jsonResponse = restClient.get(url.toString(), String.class);
        return extractListResult(jsonResponse);
    }

    @Override
    public IncidentResponse updateIncident(String sysId, UpdateIncidentRequest request) {
        log.info("Updating incident sys_id [{}] in ServiceNow", sysId);
        String endpoint = getIncidentEndpoint() + "/" + sysId;
        String jsonResponse = restClient.patch(endpoint, request, String.class);
        return extractSingleResult(jsonResponse);
    }

    @Override
    public IncidentResponse resolveIncident(String sysId, String closeCode, String closeNotes) {
        log.info("Resolving incident sys_id [{}] with closeCode: {}", sysId, closeCode);
        UpdateIncidentRequest request = new UpdateIncidentRequest();
        request.setState("6"); // Resolved state in ServiceNow ITSM
        request.setCloseCode(StringUtils.hasText(closeCode) ? closeCode : "Solved (Permanently)");
        request.setCloseNotes(StringUtils.hasText(closeNotes) ? closeNotes : "Resolved via Integration Platform");
        return updateIncident(sysId, request);
    }

    @Override
    public IncidentResponse closeIncident(String sysId, String closeNotes) {
        log.info("Closing incident sys_id [{}] in ServiceNow", sysId);
        UpdateIncidentRequest request = new UpdateIncidentRequest();
        request.setState("7"); // Closed state in ServiceNow ITSM
        request.setCloseNotes(StringUtils.hasText(closeNotes) ? closeNotes : "Closed via Integration Platform");
        return updateIncident(sysId, request);
    }

    private IncidentResponse extractSingleResult(String rawJson) {
        try {
            ServiceNowTableResponse<IncidentResponse> wrapper = objectMapper.readValue(
                    rawJson,
                    new TypeReference<>() {}
            );
            return wrapper.getResult();
        } catch (Exception ex) {
            log.error("Failed to parse ServiceNow incident JSON response: {}", rawJson, ex);
            throw new ServiceNowApiException("Failed to parse incident response from ServiceNow: " + ex.getMessage(), ex);
        }
    }

    private List<IncidentResponse> extractListResult(String rawJson) {
        try {
            ServiceNowTableResponse<List<IncidentResponse>> wrapper = objectMapper.readValue(
                    rawJson,
                    new TypeReference<>() {}
            );
            return wrapper.getResult() != null ? wrapper.getResult() : List.of();
        } catch (Exception ex) {
            log.error("Failed to parse ServiceNow incident list JSON response: {}", rawJson, ex);
            throw new ServiceNowApiException("Failed to parse incident list response from ServiceNow: " + ex.getMessage(), ex);
        }
    }
}
