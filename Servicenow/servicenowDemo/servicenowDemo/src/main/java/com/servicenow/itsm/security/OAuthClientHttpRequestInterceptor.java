package com.servicenow.itsm.security;

import com.servicenow.itsm.authentication.service.OAuthTokenService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.HttpHeaders;
import org.springframework.http.HttpRequest;
import org.springframework.http.HttpStatus;
import org.springframework.http.MediaType;
import org.springframework.http.client.ClientHttpRequestExecution;
import org.springframework.http.client.ClientHttpRequestInterceptor;
import org.springframework.http.client.ClientHttpResponse;
import org.springframework.stereotype.Component;

import java.io.IOException;

@Component
public class OAuthClientHttpRequestInterceptor implements ClientHttpRequestInterceptor {

    private static final Logger log = LoggerFactory.getLogger(OAuthClientHttpRequestInterceptor.class);

    private final OAuthTokenService tokenService;

    public OAuthClientHttpRequestInterceptor(OAuthTokenService tokenService) {
        this.tokenService = tokenService;
    }

    @Override
    public ClientHttpResponse intercept(HttpRequest request, byte[] body, ClientHttpRequestExecution execution)
            throws IOException {

        // Do not intercept oauth token endpoint itself
        if (request.getURI().getPath().contains("/oauth_token.do")) {
            return execution.execute(request, body);
        }

        String token = tokenService.getAccessToken();
        request.getHeaders().set(HttpHeaders.AUTHORIZATION, "Bearer " + token);

        if (!request.getHeaders().containsKey(HttpHeaders.ACCEPT)) {
            request.getHeaders().set(HttpHeaders.ACCEPT, MediaType.APPLICATION_JSON_VALUE);
        }

        ClientHttpResponse response = execution.execute(request, body);

        // If unauthorized, evict token cache so the next attempt gets a fresh token
        if (response.getStatusCode() == HttpStatus.UNAUTHORIZED) {
            log.warn("Received 401 Unauthorized from ServiceNow API. Invalidating cached OAuth token.");
            tokenService.evictToken();
        }

        return response;
    }
}
