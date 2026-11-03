package com.servicenow.itsm.majorincident.service;

import com.servicenow.itsm.majorincident.dto.MajorIncidentEscalationRequest;
import com.servicenow.itsm.majorincident.dto.MajorIncidentResponse;

import java.util.List;

public interface MajorIncidentService {

    MajorIncidentResponse escalateToMajorIncident(MajorIncidentEscalationRequest request);

    List<MajorIncidentResponse> getActiveMajorIncidents();

    MajorIncidentResponse demoteMajorIncident(String incidentSysId, String reason);
}
