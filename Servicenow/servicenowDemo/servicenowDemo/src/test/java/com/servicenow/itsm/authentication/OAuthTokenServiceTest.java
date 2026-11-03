package com.servicenow.itsm.authentication;

import com.servicenow.itsm.authentication.dto.OAuthTokenResponse;
import com.servicenow.itsm.authentication.model.CachedAccessToken;
import com.servicenow.itsm.authentication.service.OAuthTokenServiceImpl;
import com.servicenow.itsm.config.ServiceNowProperties;
import com.servicenow.itsm.exception.ServiceNowAuthException;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.mockito.junit.jupiter.MockitoSettings;
import org.mockito.quality.Strictness;
import org.springframework.web.client.RestClient;

import java.time.Instant;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
@MockitoSettings(strictness = Strictness.LENIENT)
class OAuthTokenServiceTest {

    @Mock
    private RestClient authRestClient;

    @Mock
    private RestClient.RequestBodyUriSpec requestBodyUriSpec;

    @Mock
    private RestClient.RequestBodySpec requestBodySpec;

    @Mock
    private RestClient.ResponseSpec responseSpec;

    private ServiceNowProperties properties;
    private OAuthTokenServiceImpl tokenService;

    @BeforeEach
    void setUp() {
        properties = new ServiceNowProperties();
        properties.setBaseUrl("https://dev410931.service-now.com");
        properties.getOauth().setClientId("test-client-id");
        properties.getOauth().setClientSecret("test-client-secret");
        properties.getOauth().setGrantType("client_credentials");
        properties.getOauth().setTokenSafetyMarginSeconds(60);

        tokenService = new OAuthTokenServiceImpl(authRestClient, properties);
    }

    @Test
    @DisplayName("Should successfully fetch and cache new OAuth token")
    void testGetAccessToken_Success() {
        OAuthTokenResponse tokenResponse = new OAuthTokenResponse("test-access-token-12345", "Bearer", 1800L);

        when(authRestClient.post()).thenReturn(requestBodyUriSpec);
        when(requestBodyUriSpec.uri(anyString())).thenReturn(requestBodySpec);
        when(requestBodySpec.contentType(any())).thenReturn(requestBodySpec);
        when(requestBodySpec.accept(any())).thenReturn(requestBodySpec);
        doReturn(requestBodySpec).when(requestBodySpec).body(any(Object.class));
        when(requestBodySpec.retrieve()).thenReturn(responseSpec);
        when(responseSpec.body(OAuthTokenResponse.class)).thenReturn(tokenResponse);

        // First invocation - acquires token from endpoint
        String token1 = tokenService.getAccessToken();
        assertEquals("test-access-token-12345", token1);

        // Second invocation - should reuse cached token without hitting endpoint again
        String token2 = tokenService.getAccessToken();
        assertEquals("test-access-token-12345", token2);

        verify(authRestClient, times(1)).post();
    }

    @Test
    @DisplayName("Should validate client id and secret presence")
    void testMissingCredentials_ThrowsException() {
        properties.getOauth().setClientId("your_client_id_here");

        ServiceNowAuthException ex = assertThrows(ServiceNowAuthException.class, () -> {
            tokenService.getAccessToken();
        });

        assertTrue(ex.getMessage().contains("client-id is not configured"));
    }

    @Test
    @DisplayName("CachedAccessToken expiration and safety margin calculation")
    void testCachedTokenExpiry() {
        Instant past = Instant.now().minusSeconds(10);
        CachedAccessToken expiredToken = new CachedAccessToken("expired-token", "Bearer", past);
        assertTrue(expiredToken.isExpired(0));

        Instant soon = Instant.now().plusSeconds(30);
        CachedAccessToken expiringSoon = new CachedAccessToken("soon-token", "Bearer", soon);
        assertTrue(expiringSoon.isExpired(60), "Should be treated as expired when within safety margin");
        assertFalse(expiringSoon.isExpired(10), "Should not be treated as expired when well within safety margin");
    }

    @Test
    @DisplayName("CachedAccessToken masking")
    void testTokenMasking() {
        CachedAccessToken token = new CachedAccessToken("abcdefghijklmnopqrstuvwxyz", "Bearer", Instant.now().plusSeconds(1800));
        assertEquals("abcd...wxyz", token.getMaskedToken());
    }
}
