package com.servicenow.itsm.incident.service;

import com.servicenow.itsm.incident.dto.CreateIncidentRequest;
import com.servicenow.itsm.incident.dto.IncidentQueryCriteria;
import com.servicenow.itsm.incident.dto.IncidentResponse;
import com.servicenow.itsm.incident.dto.UpdateIncidentRequest;

import java.util.List;

public interface IncidentService {

    IncidentResponse createIncident(CreateIncidentRequest request);

    IncidentResponse getIncidentById(String sysIdOrNumber);

    List<IncidentResponse> queryIncidents(IncidentQueryCriteria criteria);

    IncidentResponse updateIncident(String sysId, UpdateIncidentRequest request);

    IncidentResponse resolveIncident(String sysId, String closeCode, String closeNotes);

    IncidentResponse closeIncident(String sysId, String closeNotes);
}
