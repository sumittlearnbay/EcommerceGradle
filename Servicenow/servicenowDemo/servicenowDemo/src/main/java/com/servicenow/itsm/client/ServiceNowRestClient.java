package com.servicenow.itsm.client;

import com.servicenow.itsm.exception.ServiceNowApiException;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.http.HttpStatusCode;
import org.springframework.http.MediaType;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;
import org.springframework.web.client.RestClientResponseException;

import java.util.Map;

@Component
public class ServiceNowRestClient {

    private static final Logger log = LoggerFactory.getLogger(ServiceNowRestClient.class);

    private final RestClient restClient;

    public ServiceNowRestClient(@Qualifier("serviceNowRestClientBean") RestClient restClient) {
        this.restClient = restClient;
    }

    public <T> T get(String uri, Class<T> responseType) {
        return get(uri, responseType, Map.of());
    }

    public <T> T get(String uri, Class<T> responseType, Map<String, ?> uriVariables) {
        try {
            log.debug("Executing GET request to ServiceNow: {}", uri);
            return restClient.get()
                    .uri(uri, uriVariables)
                    .accept(MediaType.APPLICATION_JSON)
                    .retrieve()
                    .body(responseType);
        } catch (RestClientResponseException ex) {
            handleClientException("GET", uri, ex);
            return null;
        } catch (Exception ex) {
            handleGenericException("GET", uri, ex);
            return null;
        }
    }

    public <T> T post(String uri, Object requestBody, Class<T> responseType) {
        try {
            log.debug("Executing POST request to ServiceNow: {}", uri);
            return restClient.post()
                    .uri(uri)
                    .contentType(MediaType.APPLICATION_JSON)
                    .accept(MediaType.APPLICATION_JSON)
                    .body(requestBody)
                    .retrieve()
                    .body(responseType);
        } catch (RestClientResponseException ex) {
            handleClientException("POST", uri, ex);
            return null;
        } catch (Exception ex) {
            handleGenericException("POST", uri, ex);
            return null;
        }
    }

    public <T> T patch(String uri, Object requestBody, Class<T> responseType) {
        try {
            log.debug("Executing PATCH request to ServiceNow: {}", uri);
            return restClient.patch()
                    .uri(uri)
                    .contentType(MediaType.APPLICATION_JSON)
                    .accept(MediaType.APPLICATION_JSON)
                    .body(requestBody)
                    .retrieve()
                    .body(responseType);
        } catch (RestClientResponseException ex) {
            handleClientException("PATCH", uri, ex);
            return null;
        } catch (Exception ex) {
            handleGenericException("PATCH", uri, ex);
            return null;
        }
    }

    public <T> T put(String uri, Object requestBody, Class<T> responseType) {
        try {
            log.debug("Executing PUT request to ServiceNow: {}", uri);
            return restClient.put()
                    .uri(uri)
                    .contentType(MediaType.APPLICATION_JSON)
                    .accept(MediaType.APPLICATION_JSON)
                    .body(requestBody)
                    .retrieve()
                    .body(responseType);
        } catch (RestClientResponseException ex) {
            handleClientException("PUT", uri, ex);
            return null;
        } catch (Exception ex) {
            handleGenericException("PUT", uri, ex);
            return null;
        }
    }

    public void delete(String uri) {
        try {
            log.debug("Executing DELETE request to ServiceNow: {}", uri);
            restClient.delete()
                    .uri(uri)
                    .retrieve()
                    .toBodilessEntity();
        } catch (RestClientResponseException ex) {
            handleClientException("DELETE", uri, ex);
        } catch (Exception ex) {
            handleGenericException("DELETE", uri, ex);
        }
    }

    /**
     * Executes a ping against ServiceNow Table API (Incident table with limit 1)
     * to verify both OAuth token validity and platform connectivity.
     */
    public String verifyAuthenticatedAccess() {
        String testEndpoint = "/api/now/table/incident?sysparm_limit=1&sysparm_fields=sys_id,number";
        log.info("Verifying authenticated access against ServiceNow: {}", testEndpoint);
        return get(testEndpoint, String.class);
    }

    private void handleClientException(String method, String uri, RestClientResponseException ex) {
        HttpStatusCode status = ex.getStatusCode();
        String body = ex.getResponseBodyAsString();
        log.error("ServiceNow {} {} failed with HTTP {}: {}", method, uri, status, body);
        throw new ServiceNowApiException(
                "ServiceNow API call failed [" + method + " " + uri + "] HTTP " + status + ": " + body,
                status,
                body
        );
    }

    private void handleGenericException(String method, String uri, Exception ex) {
        log.error("Unexpected error during ServiceNow {} {}: {}", method, uri, ex.getMessage(), ex);
        throw new ServiceNowApiException("Unexpected failure communicating with ServiceNow: " + ex.getMessage(), ex);
    }
}
