package com.servicenow.itsm.staging.controller;

import com.servicenow.itsm.staging.dto.ImportSetBatchRequest;
import com.servicenow.itsm.staging.dto.ImportSetBatchResponse;
import com.servicenow.itsm.staging.service.StagingService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/v1/staging")
public class StagingController {

    private final StagingService stagingService;

    public StagingController(StagingService stagingService) {
        this.stagingService = stagingService;
    }

    @PostMapping("/import")
    public ResponseEntity<ImportSetBatchResponse> processImportSetBatch(
            @Valid @RequestBody ImportSetBatchRequest request) {
        ImportSetBatchResponse response = stagingService.processImportSetBatch(request);
        return ResponseEntity.status(HttpStatus.ACCEPTED).body(response);
    }
}
