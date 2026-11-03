package com.servicenow.itsm.exception;

import org.springframework.http.HttpStatusCode;

public class ServiceNowAuthException extends ServiceNowApiException {

    public ServiceNowAuthException(String message) {
        super(message);
    }

    public ServiceNowAuthException(String message, Throwable cause) {
        super(message, cause);
    }

    public ServiceNowAuthException(String message, HttpStatusCode statusCode, String rawResponseBody) {
        super(message, statusCode, rawResponseBody);
    }
}
