package com.servicenow.itsm.change.service;

import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.servicenow.itsm.change.dto.ChangeResponse;
import com.servicenow.itsm.change.dto.CreateChangeRequest;
import com.servicenow.itsm.client.ServiceNowRestClient;
import com.servicenow.itsm.client.ServiceNowTableResponse;
import com.servicenow.itsm.config.ServiceNowProperties;
import com.servicenow.itsm.exception.ServiceNowApiException;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;
import org.springframework.util.StringUtils;

import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.Map;

@Service
public class ChangeServiceImpl implements ChangeService {

    private static final Logger log = LoggerFactory.getLogger(ChangeServiceImpl.class);

    private final ServiceNowRestClient restClient;
    private final ServiceNowProperties properties;
    private final ObjectMapper objectMapper;

    public ChangeServiceImpl(ServiceNowRestClient restClient,
                             ServiceNowProperties properties,
                             ObjectMapper objectMapper) {
        this.restClient = restClient;
        this.properties = properties;
        this.objectMapper = objectMapper;
    }

    private String getChangeEndpoint() {
        return properties.getEndpoints().getOrDefault("change-request", "/api/now/table/change_request");
    }

    @Override
    public ChangeResponse createChange(CreateChangeRequest request) {
        log.info("Submitting Change Request in ServiceNow: {}", request.getShortDescription());
        String jsonResponse = restClient.post(getChangeEndpoint(), request, String.class);
        return extractSingleResult(jsonResponse);
    }

    @Override
    public ChangeResponse getChangeById(String sysIdOrNumber) {
        if (!StringUtils.hasText(sysIdOrNumber)) {
            throw new IllegalArgumentException("Change sys_id or number cannot be empty");
        }

        if (sysIdOrNumber.toUpperCase().startsWith("CHG")) {
            log.info("Searching change request by number: {}", sysIdOrNumber);
            String query = URLEncoder.encode("number=" + sysIdOrNumber, StandardCharsets.UTF_8);
            String url = getChangeEndpoint() + "?sysparm_query=" + query + "&sysparm_limit=1";
            String json = restClient.get(url, String.class);
            List<ChangeResponse> list = extractListResult(json);
            if (list.isEmpty()) {
                throw new ServiceNowApiException("Change request not found with number: " + sysIdOrNumber);
            }
            return list.getFirst();
        } else {
            String url = getChangeEndpoint() + "/" + sysIdOrNumber;
            String json = restClient.get(url, String.class);
            return extractSingleResult(json);
        }
    }

    @Override
    public List<ChangeResponse> queryChanges(String type, String state, int limit) {
        StringBuilder sb = new StringBuilder();
        if (StringUtils.hasText(type)) {
            sb.append("type=").append(type).append("^");
        }
        if (StringUtils.hasText(state)) {
            sb.append("state=").append(state).append("^");
        }
        if (sb.length() > 0 && sb.charAt(sb.length() - 1) == '^') {
            sb.setLength(sb.length() - 1);
        }

        StringBuilder url = new StringBuilder(getChangeEndpoint()).append("?");
        if (sb.length() > 0) {
            url.append("sysparm_query=").append(URLEncoder.encode(sb.toString(), StandardCharsets.UTF_8)).append("&");
        }
        url.append("sysparm_limit=").append(limit > 0 ? limit : 10);

        String json = restClient.get(url.toString(), String.class);
        return extractListResult(json);
    }

    @Override
    public ChangeResponse updateChange(String sysId, Map<String, Object> updates) {
        log.info("Updating change request sys_id [{}]", sysId);
        String url = getChangeEndpoint() + "/" + sysId;
        String json = restClient.patch(url, updates, String.class);
        return extractSingleResult(json);
    }

    private ChangeResponse extractSingleResult(String rawJson) {
        try {
            ServiceNowTableResponse<ChangeResponse> wrapper = objectMapper.readValue(
                    rawJson,
                    new TypeReference<>() {}
            );
            return wrapper.getResult();
        } catch (Exception ex) {
            log.error("Failed to parse Change Request JSON: {}", rawJson, ex);
            throw new ServiceNowApiException("Failed to parse change response: " + ex.getMessage(), ex);
        }
    }

    private List<ChangeResponse> extractListResult(String rawJson) {
        try {
            ServiceNowTableResponse<List<ChangeResponse>> wrapper = objectMapper.readValue(
                    rawJson,
                    new TypeReference<>() {}
            );
            return wrapper.getResult() != null ? wrapper.getResult() : List.of();
        } catch (Exception ex) {
            log.error("Failed to parse Change Request list JSON: {}", rawJson, ex);
            throw new ServiceNowApiException("Failed to parse change list: " + ex.getMessage(), ex);
        }
    }
}
