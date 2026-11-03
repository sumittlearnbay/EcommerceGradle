package com.servicenow.itsm.authentication.model;

import java.time.Instant;

public class CachedAccessToken {

    private final String accessToken;
    private final String tokenType;
    private final Instant expiresAt;

    public CachedAccessToken(String accessToken, String tokenType, Instant expiresAt) {
        this.accessToken = accessToken;
        this.tokenType = tokenType != null ? tokenType : "Bearer";
        this.expiresAt = expiresAt;
    }

    public String getAccessToken() {
        return accessToken;
    }

    public String getTokenType() {
        return tokenType;
    }

    public Instant getExpiresAt() {
        return expiresAt;
    }

    public boolean isExpired(int safetyMarginSeconds) {
        if (expiresAt == null) {
            return false;
        }
        return Instant.now().plusSeconds(safetyMarginSeconds).isAfter(expiresAt);
    }

    public String getMaskedToken() {
        if (accessToken == null || accessToken.length() < 8) {
            return "***";
        }
        return accessToken.substring(0, 4) + "..." + accessToken.substring(accessToken.length() - 4);
    }

    public long getSecondsRemaining() {
        if (expiresAt == null) {
            return Long.MAX_VALUE;
        }
        long remaining = expiresAt.getEpochSecond() - Instant.now().getEpochSecond();
        return Math.max(0, remaining);
    }
}
