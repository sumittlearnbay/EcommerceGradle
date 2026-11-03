package com.servicenow.itsm.authentication.service;

import com.servicenow.itsm.authentication.dto.OAuthTokenResponse;
import com.servicenow.itsm.authentication.model.CachedAccessToken;
import com.servicenow.itsm.config.ServiceNowProperties;
import com.servicenow.itsm.exception.ServiceNowAuthException;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.http.HttpStatusCode;
import org.springframework.http.MediaType;
import org.springframework.stereotype.Service;
import org.springframework.util.LinkedMultiValueMap;
import org.springframework.util.MultiValueMap;
import org.springframework.util.StringUtils;
import org.springframework.web.client.RestClient;
import org.springframework.web.client.RestClientResponseException;

import java.time.Instant;
import java.util.concurrent.locks.ReentrantLock;

@Service
public class OAuthTokenServiceImpl implements OAuthTokenService {

    private static final Logger log = LoggerFactory.getLogger(OAuthTokenServiceImpl.class);

    private final RestClient authRestClient;
    private final ServiceNowProperties properties;
    private final ReentrantLock lock = new ReentrantLock();

    private volatile CachedAccessToken cachedToken;

    public OAuthTokenServiceImpl(@Qualifier("authRestClient") RestClient authRestClient,
                                 ServiceNowProperties properties) {
        this.authRestClient = authRestClient;
        this.properties = properties;
    }

    @Override
    public String getAccessToken() {
        CachedAccessToken token = this.cachedToken;
        int safetyMargin = properties.getOauth().getTokenSafetyMarginSeconds();

        if (token != null && !token.isExpired(safetyMargin)) {
            return token.getAccessToken();
        }

        lock.lock();
        try {
            // Double-checked locking pattern
            token = this.cachedToken;
            if (token != null && !token.isExpired(safetyMargin)) {
                return token.getAccessToken();
            }

            CachedAccessToken refreshed = fetchNewAccessToken();
            this.cachedToken = refreshed;
            return refreshed.getAccessToken();
        } finally {
            lock.unlock();
        }
    }

    @Override
    public CachedAccessToken getCachedTokenInfo() {
        return this.cachedToken;
    }

    @Override
    public CachedAccessToken refreshToken() {
        lock.lock();
        try {
            CachedAccessToken refreshed = fetchNewAccessToken();
            this.cachedToken = refreshed;
            return refreshed;
        } finally {
            lock.unlock();
        }
    }

    @Override
    public void evictToken() {
        lock.lock();
        try {
            log.info("Evicting cached ServiceNow OAuth token from memory");
            this.cachedToken = null;
        } finally {
            lock.unlock();
        }
    }

    private CachedAccessToken fetchNewAccessToken() {
        ServiceNowProperties.OAuth oauthProps = properties.getOauth();
        validateOAuthConfiguration(oauthProps);

        log.info("Requesting fresh OAuth token from ServiceNow [{}{}] for client_id [{}] using grant_type [{}]",
                properties.getBaseUrl(), oauthProps.getTokenEndpoint(),
                maskClientId(oauthProps.getClientId()), oauthProps.getGrantType());

        MultiValueMap<String, String> formBody = new LinkedMultiValueMap<>();
        formBody.add("grant_type", oauthProps.getGrantType());
        formBody.add("client_id", oauthProps.getClientId());
        formBody.add("client_secret", oauthProps.getClientSecret());

        if ("password".equalsIgnoreCase(oauthProps.getGrantType())) {
            if (!StringUtils.hasText(oauthProps.getUsername()) || !StringUtils.hasText(oauthProps.getPassword())) {
                throw new ServiceNowAuthException("Username and password must be provided when using password grant type");
            }
            formBody.add("username", oauthProps.getUsername());
            formBody.add("password", oauthProps.getPassword());
        }

        try {
            OAuthTokenResponse response = authRestClient.post()
                    .uri(oauthProps.getTokenEndpoint())
                    .contentType(MediaType.APPLICATION_FORM_URLENCODED)
                    .accept(MediaType.APPLICATION_JSON)
                    .body(formBody)
                    .retrieve()
                    .body(OAuthTokenResponse.class);

            if (response == null || !StringUtils.hasText(response.getAccessToken())) {
                String errorMsg = response != null && response.getError() != null
                        ? response.getError() + ": " + response.getErrorDescription()
                        : "Empty token response received from ServiceNow";
                throw new ServiceNowAuthException("Failed to acquire OAuth token: " + errorMsg);
            }

            long expiresInSeconds = response.getExpiresIn() != null ? response.getExpiresIn() : 1800;
            Instant expiresAt = Instant.now().plusSeconds(expiresInSeconds);

            CachedAccessToken newToken = new CachedAccessToken(
                    response.getAccessToken(),
                    response.getTokenType(),
                    expiresAt
            );

            log.info("Successfully acquired ServiceNow OAuth token. Expires in {} seconds (at {})",
                    expiresInSeconds, expiresAt);

            return newToken;

        } catch (RestClientResponseException ex) {
            HttpStatusCode status = ex.getStatusCode();
            String responseBody = ex.getResponseBodyAsString();
            log.error("ServiceNow OAuth endpoint rejected request with HTTP {}: {}", status, responseBody);
            throw new ServiceNowAuthException(
                    "ServiceNow OAuth token request failed with HTTP " + status + ": " + responseBody,
                    status,
                    responseBody
            );
        } catch (Exception ex) {
            log.error("Network or unexpected error while acquiring ServiceNow OAuth token: {}", ex.getMessage(), ex);
            throw new ServiceNowAuthException("Unable to contact ServiceNow OAuth endpoint: " + ex.getMessage(), ex);
        }
    }

    private void validateOAuthConfiguration(ServiceNowProperties.OAuth oauthProps) {
        if (!StringUtils.hasText(oauthProps.getClientId()) || "your_client_id_here".equals(oauthProps.getClientId())) {
            throw new ServiceNowAuthException("ServiceNow OAuth client-id is not configured. Please set SERVICENOW_CLIENT_ID environment variable or update application.yml.");
        }
        if (!StringUtils.hasText(oauthProps.getClientSecret()) || "your_client_secret_here".equals(oauthProps.getClientSecret())) {
            throw new ServiceNowAuthException("ServiceNow OAuth client-secret is not configured. Please set SERVICENOW_CLIENT_SECRET environment variable or update application.yml.");
        }
    }

    private String maskClientId(String clientId) {
        if (!StringUtils.hasText(clientId) || clientId.length() < 6) {
            return "***";
        }
        return clientId.substring(0, 3) + "..." + clientId.substring(clientId.length() - 3);
    }
}
