package com.servicenow.itsm;

import com.servicenow.itsm.config.ServiceNowProperties;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.context.properties.EnableConfigurationProperties;

@SpringBootApplication
@EnableConfigurationProperties(ServiceNowProperties.class)
public class ServiceNowItsmPlatformApplication {

    public static void main(String[] args) {
        SpringApplication.run(ServiceNowItsmPlatformApplication.class, args);
    }
}
