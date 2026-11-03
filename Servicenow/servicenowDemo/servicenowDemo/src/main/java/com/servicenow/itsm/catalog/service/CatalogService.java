package com.servicenow.itsm.catalog.service;

import com.servicenow.itsm.catalog.dto.CatalogOrderRequest;
import com.servicenow.itsm.catalog.dto.CatalogOrderResponse;

public interface CatalogService {

    CatalogOrderResponse orderCatalogItem(CatalogOrderRequest request);

    CatalogOrderResponse getRequestedItemStatus(String reqItemSysIdOrNumber);
}
