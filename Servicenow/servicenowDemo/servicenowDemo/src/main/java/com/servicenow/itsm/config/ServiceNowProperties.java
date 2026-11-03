package com.servicenow.itsm.config;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.validation.annotation.Validated;

import java.util.Map;

@ConfigurationProperties(prefix = "servicenow")
@Validated
public class ServiceNowProperties {

    @NotBlank(message = "ServiceNow base URL must not be blank")
    private String baseUrl;

    @NotNull
    private OAuth oauth = new OAuth();

    @NotNull
    private Http http = new Http();

    private Map<String, String> endpoints = Map.of(
            "incident", "/api/now/table/incident",
            "import-set", "/api/now/import",
            "change-request", "/api/now/table/change_request",
            "service-catalog", "/api/now/table/sc_req_item"
    );

    public String getBaseUrl() {
        return baseUrl;
    }

    public void setBaseUrl(String baseUrl) {
        this.baseUrl = baseUrl;
    }

    public OAuth getOauth() {
        return oauth;
    }

    public void setOauth(OAuth oauth) {
        this.oauth = oauth;
    }

    public Http getHttp() {
        return http;
    }

    public void setHttp(Http http) {
        this.http = http;
    }

    public Map<String, String> getEndpoints() {
        return endpoints;
    }

    public void setEndpoints(Map<String, String> endpoints) {
        this.endpoints = endpoints;
    }

    public static class OAuth {
        private String tokenEndpoint = "/oauth_token.do";
        private String clientId;
        private String clientSecret;
        private String grantType = "client_credentials";
        private String username;
        private String password;
        private int tokenSafetyMarginSeconds = 60;

        public String getTokenEndpoint() {
            return tokenEndpoint;
        }

        public void setTokenEndpoint(String tokenEndpoint) {
            this.tokenEndpoint = tokenEndpoint;
        }

        public String getClientId() {
            return clientId;
        }

        public void setClientId(String clientId) {
            this.clientId = clientId;
        }

        public String getClientSecret() {
            return clientSecret;
        }

        public void setClientSecret(String clientSecret) {
            this.clientSecret = clientSecret;
        }

        public String getGrantType() {
            return grantType;
        }

        public void setGrantType(String grantType) {
            this.grantType = grantType;
        }

        public String getUsername() {
            return username;
        }

        public void setUsername(String username) {
            this.username = username;
        }

        public String getPassword() {
            return password;
        }

        public void setPassword(String password) {
            this.password = password;
        }

        public int getTokenSafetyMarginSeconds() {
            return tokenSafetyMarginSeconds;
        }

        public void setTokenSafetyMarginSeconds(int tokenSafetyMarginSeconds) {
            this.tokenSafetyMarginSeconds = tokenSafetyMarginSeconds;
        }
    }

    public static class Http {
        private int connectTimeoutMs = 10000;
        private int readTimeoutMs = 30000;
        private int maxConnections = 100;
        private int maxConnectionsPerRoute = 20;

        public int getConnectTimeoutMs() {
            return connectTimeoutMs;
        }

        public void setConnectTimeoutMs(int connectTimeoutMs) {
            this.connectTimeoutMs = connectTimeoutMs;
        }

        public int getReadTimeoutMs() {
            return readTimeoutMs;
        }

        public void setReadTimeoutMs(int readTimeoutMs) {
            this.readTimeoutMs = readTimeoutMs;
        }

        public int getMaxConnections() {
            return maxConnections;
        }

        public void setMaxConnections(int maxConnections) {
            this.maxConnections = maxConnections;
        }

        public int getMaxConnectionsPerRoute() {
            return maxConnectionsPerRoute;
        }

        public void setMaxConnectionsPerRoute(int maxConnectionsPerRoute) {
            this.maxConnectionsPerRoute = maxConnectionsPerRoute;
        }
    }
}
