package com.servicenow.itsm.change.service;

import com.servicenow.itsm.change.dto.ChangeResponse;
import com.servicenow.itsm.change.dto.CreateChangeRequest;

import java.util.List;
import java.util.Map;

public interface ChangeService {

    ChangeResponse createChange(CreateChangeRequest request);

    ChangeResponse getChangeById(String sysIdOrNumber);

    List<ChangeResponse> queryChanges(String type, String state, int limit);

    ChangeResponse updateChange(String sysId, Map<String, Object> updates);
}
