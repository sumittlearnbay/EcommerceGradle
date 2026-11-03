package com.servicenow.itsm.exception;

import org.springframework.http.HttpStatusCode;

public class ServiceNowApiException extends RuntimeException {

    private final HttpStatusCode statusCode;
    private final String rawResponseBody;

    public ServiceNowApiException(String message) {
        super(message);
        this.statusCode = null;
        this.rawResponseBody = null;
    }

    public ServiceNowApiException(String message, Throwable cause) {
        super(message, cause);
        this.statusCode = null;
        this.rawResponseBody = null;
    }

    public ServiceNowApiException(String message, HttpStatusCode statusCode, String rawResponseBody) {
        super(message);
        this.statusCode = statusCode;
        this.rawResponseBody = rawResponseBody;
    }

    public HttpStatusCode getStatusCode() {
        return statusCode;
    }

    public String getRawResponseBody() {
        return rawResponseBody;
    }
}
