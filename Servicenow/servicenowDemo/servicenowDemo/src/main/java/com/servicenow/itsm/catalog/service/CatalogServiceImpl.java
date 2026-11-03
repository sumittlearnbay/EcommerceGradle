package com.servicenow.itsm.catalog.service;

import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.servicenow.itsm.catalog.dto.CatalogOrderRequest;
import com.servicenow.itsm.catalog.dto.CatalogOrderResponse;
import com.servicenow.itsm.client.ServiceNowRestClient;
import com.servicenow.itsm.client.ServiceNowTableResponse;
import com.servicenow.itsm.exception.ServiceNowApiException;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.HashMap;
import java.util.Map;

@Service
public class CatalogServiceImpl implements CatalogService {

    private static final Logger log = LoggerFactory.getLogger(CatalogServiceImpl.class);

    private final ServiceNowRestClient restClient;
    private final ObjectMapper objectMapper;

    public CatalogServiceImpl(ServiceNowRestClient restClient, ObjectMapper objectMapper) {
        this.restClient = restClient;
        this.objectMapper = objectMapper;
    }

    @Override
    public CatalogOrderResponse orderCatalogItem(CatalogOrderRequest request) {
        log.info("Ordering Service Catalog Item [cat_item_id: {}]", request.getCatItemId());
        String orderEndpoint = "/api/sn_sc/servicecatalog/items/" + request.getCatItemId() + "/order_now";

        Map<String, Object> body = new HashMap<>();
        body.put("sysparm_quantity", request.getQuantity());
        if (request.getVariables() != null) {
            body.put("variables", request.getVariables());
        }

        try {
            String json = restClient.post(orderEndpoint, body, String.class);
            ServiceNowTableResponse<Map<String, Object>> wrapper = objectMapper.readValue(
                    json, new TypeReference<>() {}
            );
            Map<String, Object> res = wrapper.getResult();

            CatalogOrderResponse response = new CatalogOrderResponse();
            if (res != null) {
                response.setRequestId((String) res.get("request_id"));
                response.setRequestNumber((String) res.get("request_number"));
                response.setStatusMessage("Catalog item ordered successfully");
            }
            return response;
        } catch (Exception ex) {
            log.warn("Direct Service Catalog API failed, falling back to sc_req_item Table API: {}", ex.getMessage());
            // Fallback via Table API
            Map<String, Object> tableItem = new HashMap<>();
            tableItem.put("cat_item", request.getCatItemId());
            tableItem.put("quantity", request.getQuantity());
            if (request.getRequestedFor() != null) {
                tableItem.put("request.requested_for", request.getRequestedFor());
            }

            String json = restClient.post("/api/now/table/sc_req_item", tableItem, String.class);
            return extractTableResult(json);
        }
    }

    @Override
    public CatalogOrderResponse getRequestedItemStatus(String reqItemSysIdOrNumber) {
        log.info("Retrieving status for Catalog Requested Item [{}]", reqItemSysIdOrNumber);
        String endpoint = "/api/now/table/sc_req_item/" + reqItemSysIdOrNumber;
        String json = restClient.get(endpoint, String.class);
        return extractTableResult(json);
    }

    private CatalogOrderResponse extractTableResult(String json) {
        try {
            ServiceNowTableResponse<Map<String, Object>> wrapper = objectMapper.readValue(
                    json, new TypeReference<>() {}
            );
            Map<String, Object> map = wrapper.getResult();
            CatalogOrderResponse resp = new CatalogOrderResponse();
            if (map != null) {
                resp.setRequestItemId((String) map.get("sys_id"));
                resp.setRequestItemNumber((String) map.get("number"));
                resp.setStage((String) map.get("stage"));
                resp.setState((String) map.get("state"));
                resp.setStatusMessage("Success");
            }
            return resp;
        } catch (Exception ex) {
            log.error("Failed to parse sc_req_item response: {}", json, ex);
            throw new ServiceNowApiException("Failed to parse Catalog Request Item response: " + ex.getMessage(), ex);
        }
    }
}
