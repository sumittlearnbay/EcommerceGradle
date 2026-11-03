package com.servicenow.itsm.client;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;

@JsonIgnoreProperties(ignoreUnknown = true)
public class ServiceNowTableResponse<T> {

    private T result;

    public ServiceNowTableResponse() {
    }

    public ServiceNowTableResponse(T result) {
        this.result = result;
    }

    public T getResult() {
        return result;
    }

    public void setResult(T result) {
        this.result = result;
    }
}
