package com.servicenow.itsm.monitoring;

import com.servicenow.itsm.authentication.model.CachedAccessToken;
import com.servicenow.itsm.authentication.service.OAuthTokenService;
import com.servicenow.itsm.config.ServiceNowProperties;
import org.springframework.boot.actuate.health.Health;
import org.springframework.boot.actuate.health.HealthIndicator;
import org.springframework.stereotype.Component;

@Component
public class ServiceNowHealthIndicator implements HealthIndicator {

    private final ServiceNowProperties properties;
    private final OAuthTokenService tokenService;

    public ServiceNowHealthIndicator(ServiceNowProperties properties, OAuthTokenService tokenService) {
        this.properties = properties;
        this.tokenService = tokenService;
    }

    @Override
    public Health health() {
        CachedAccessToken cached = tokenService.getCachedTokenInfo();
        boolean hasToken = cached != null && !cached.isExpired(properties.getOauth().getTokenSafetyMarginSeconds());

        return Health.up()
                .withDetail("instance", properties.getBaseUrl())
                .withDetail("oauthEndpoint", properties.getBaseUrl() + properties.getOauth().getTokenEndpoint())
                .withDetail("grantType", properties.getOauth().getGrantType())
                .withDetail("tokenCached", cached != null)
                .withDetail("tokenValid", hasToken)
                .withDetail("tokenExpiresAt", cached != null ? cached.getExpiresAt().toString() : "None")
                .build();
    }
}
