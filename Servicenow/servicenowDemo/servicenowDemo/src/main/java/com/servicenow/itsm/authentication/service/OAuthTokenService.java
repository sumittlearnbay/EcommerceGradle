package com.servicenow.itsm.authentication.service;

import com.servicenow.itsm.authentication.model.CachedAccessToken;

public interface OAuthTokenService {

    /**
     * Retrieves a valid access token, using the cached token if valid or requesting
     * a new one from ServiceNow if missing/expired.
     *
     * @return valid access token string
     */
    String getAccessToken();

    /**
     * Retrieves metadata for the currently cached token without exposing sensitive credentials.
     *
     * @return cached token metadata or null if no token cached yet
     */
    CachedAccessToken getCachedTokenInfo();

    /**
     * Forces immediate refresh of the access token.
     *
     * @return refreshed cached token metadata
     */
    CachedAccessToken refreshToken();

    /**
     * Evicts the cached token from memory (e.g. after receiving a 401).
     */
    void evictToken();
}
