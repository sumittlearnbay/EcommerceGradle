package com.servicenow.itsm.catalog.dto;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonProperty;

@JsonIgnoreProperties(ignoreUnknown = true)
public class CatalogOrderResponse {

    @JsonProperty("request_id")
    private String requestId;

    @JsonProperty("request_number")
    private String requestNumber;

    @JsonProperty("request_item_id")
    private String requestItemId;

    @JsonProperty("request_item_number")
    private String requestItemNumber;

    @JsonProperty("stage")
    private String stage;

    @JsonProperty("state")
    private String state;

    @JsonProperty("status_message")
    private String statusMessage;

    public String getRequestId() {
        return requestId;
    }

    public void setRequestId(String requestId) {
        this.requestId = requestId;
    }

    public String getRequestNumber() {
        return requestNumber;
    }

    public void setRequestNumber(String requestNumber) {
        this.requestNumber = requestNumber;
    }

    public String getRequestItemId() {
        return requestItemId;
    }

    public void setRequestItemId(String requestItemId) {
        this.requestItemId = requestItemId;
    }

    public String getRequestItemNumber() {
        return requestItemNumber;
    }

    public void setRequestItemNumber(String requestItemNumber) {
        this.requestItemNumber = requestItemNumber;
    }

    public String getStage() {
        return stage;
    }

    public void setStage(String stage) {
        this.stage = stage;
    }

    public String getState() {
        return state;
    }

    public void setState(String state) {
        this.state = state;
    }

    public String getStatusMessage() {
        return statusMessage;
    }

    public void setStatusMessage(String statusMessage) {
        this.statusMessage = statusMessage;
    }
}
