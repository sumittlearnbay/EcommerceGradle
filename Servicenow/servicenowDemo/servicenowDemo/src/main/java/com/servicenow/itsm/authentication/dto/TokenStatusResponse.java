package com.servicenow.itsm.authentication.dto;

import java.time.Instant;

public class TokenStatusResponse {

    private boolean authenticated;
    private String tokenType;
    private String maskedToken;
    private Instant expiresAt;
    private long secondsRemaining;
    private String message;

    public TokenStatusResponse() {
    }

    public TokenStatusResponse(boolean authenticated, String tokenType, String maskedToken,
                               Instant expiresAt, long secondsRemaining, String message) {
        this.authenticated = authenticated;
        this.tokenType = tokenType;
        this.maskedToken = maskedToken;
        this.expiresAt = expiresAt;
        this.secondsRemaining = secondsRemaining;
        this.message = message;
    }

    public boolean isAuthenticated() {
        return authenticated;
    }

    public void setAuthenticated(boolean authenticated) {
        this.authenticated = authenticated;
    }

    public String getTokenType() {
        return tokenType;
    }

    public void setTokenType(String tokenType) {
        this.tokenType = tokenType;
    }

    public String getMaskedToken() {
        return maskedToken;
    }

    public void setMaskedToken(String maskedToken) {
        this.maskedToken = maskedToken;
    }

    public Instant getExpiresAt() {
        return expiresAt;
    }

    public void setExpiresAt(Instant expiresAt) {
        this.expiresAt = expiresAt;
    }

    public long getSecondsRemaining() {
        return secondsRemaining;
    }

    public void setSecondsRemaining(long secondsRemaining) {
        this.secondsRemaining = secondsRemaining;
    }

    public String getMessage() {
        return message;
    }

    public void setMessage(String message) {
        this.message = message;
    }
}
