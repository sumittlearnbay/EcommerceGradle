package com.servicenow.itsm.config;

import com.servicenow.itsm.security.OAuthClientHttpRequestInterceptor;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.http.client.ClientHttpRequestFactory;
import org.springframework.web.client.RestClient;

@Configuration
public class RestClientConfig {

    private final ServiceNowProperties properties;

    public RestClientConfig(ServiceNowProperties properties) {
        this.properties = properties;
    }

    /**
     * Primary authenticated RestClient bean configured with the OAuth interceptor.
     */
    @Bean(name = "serviceNowRestClientBean")
    public RestClient serviceNowRestClientBean(ClientHttpRequestFactory requestFactory,
                                               OAuthClientHttpRequestInterceptor interceptor) {
        return RestClient.builder()
                .baseUrl(properties.getBaseUrl())
                .requestFactory(requestFactory)
                .requestInterceptor(interceptor)
                .build();
    }
}
