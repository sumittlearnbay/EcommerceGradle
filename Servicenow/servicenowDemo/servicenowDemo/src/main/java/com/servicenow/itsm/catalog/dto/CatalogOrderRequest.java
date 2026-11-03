package com.servicenow.itsm.catalog.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import jakarta.validation.constraints.NotBlank;

import java.util.Map;

public class CatalogOrderRequest {

    @NotBlank(message = "cat_item_id is mandatory")
    @JsonProperty("cat_item_id")
    private String catItemId;

    @JsonProperty("requested_for")
    private String requestedFor;

    @JsonProperty("quantity")
    private int quantity = 1;

    @JsonProperty("variables")
    private Map<String, Object> variables;

    public String getCatItemId() {
        return catItemId;
    }

    public void setCatItemId(String catItemId) {
        this.catItemId = catItemId;
    }

    public String getRequestedFor() {
        return requestedFor;
    }

    public void setRequestedFor(String requestedFor) {
        this.requestedFor = requestedFor;
    }

    public int getQuantity() {
        return quantity;
    }

    public void setQuantity(int quantity) {
        this.quantity = quantity;
    }

    public Map<String, Object> getVariables() {
        return variables;
    }

    public void setVariables(Map<String, Object> variables) {
        this.variables = variables;
    }
}
