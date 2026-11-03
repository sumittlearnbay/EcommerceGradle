package com.servicenow.itsm.staging.service;

import com.servicenow.itsm.staging.dto.ImportSetBatchRequest;
import com.servicenow.itsm.staging.dto.ImportSetBatchResponse;

public interface StagingService {

    ImportSetBatchResponse processImportSetBatch(ImportSetBatchRequest request);
}
