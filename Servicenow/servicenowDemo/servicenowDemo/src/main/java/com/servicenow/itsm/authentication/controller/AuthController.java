package com.servicenow.itsm.authentication.controller;

import com.servicenow.itsm.authentication.dto.TokenStatusResponse;
import com.servicenow.itsm.authentication.model.CachedAccessToken;
import com.servicenow.itsm.authentication.service.OAuthTokenService;
import com.servicenow.itsm.client.ServiceNowRestClient;
import com.servicenow.itsm.config.ServiceNowProperties;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.Map;

@RestController
@RequestMapping("/api/v1/auth")
public class AuthController {

    private final OAuthTokenService tokenService;
    private final ServiceNowRestClient restClient;
    private final ServiceNowProperties properties;

    public AuthController(OAuthTokenService tokenService,
                          ServiceNowRestClient restClient,
                          ServiceNowProperties properties) {
        this.tokenService = tokenService;
        this.restClient = restClient;
        this.properties = properties;
    }

    @GetMapping("/status")
    public ResponseEntity<TokenStatusResponse> getTokenStatus() {
        CachedAccessToken cached = tokenService.getCachedTokenInfo();
        if (cached == null) {
            return ResponseEntity.ok(new TokenStatusResponse(
                    false,
                    null,
                    null,
                    null,
                    0,
                    "No OAuth token is currently cached in memory. Trigger /api/v1/auth/token to obtain one."
            ));
        }

        boolean valid = !cached.isExpired(properties.getOauth().getTokenSafetyMarginSeconds());
        return ResponseEntity.ok(new TokenStatusResponse(
                valid,
                cached.getTokenType(),
                cached.getMaskedToken(),
                cached.getExpiresAt(),
                cached.getSecondsRemaining(),
                valid ? "OAuth token is active and valid" : "OAuth token has expired"
        ));
    }

    @PostMapping("/token")
    public ResponseEntity<TokenStatusResponse> acquireToken() {
        CachedAccessToken token = tokenService.refreshToken();
        return ResponseEntity.ok(new TokenStatusResponse(
                true,
                token.getTokenType(),
                token.getMaskedToken(),
                token.getExpiresAt(),
                token.getSecondsRemaining(),
                "OAuth token successfully obtained and cached"
        ));
    }

    @GetMapping("/verify")
    public ResponseEntity<Map<String, Object>> verifyConnection() {
        String serviceNowResponse = restClient.verifyAuthenticatedAccess();
        CachedAccessToken token = tokenService.getCachedTokenInfo();

        return ResponseEntity.ok(Map.of(
                "status", "CONNECTED",
                "instance", properties.getBaseUrl(),
                "authentication", "OAuth 2.0 Bearer Token Verified",
                "maskedToken", token != null ? token.getMaskedToken() : "N/A",
                "sampleApiResponse", serviceNowResponse
        ));
    }
}
