# Enterprise ServiceNow ITSM Integration Platform
## Architecture, Functional Modules & Integration Reference Manual

---

## 1. Executive Summary & Technology Stack

The **Enterprise ServiceNow ITSM Integration Platform** is a resilient, enterprise-grade integration middleware built from scratch using modern cloud-native standards. It enables bi-directional communication between enterprise backends and a ServiceNow instance (`https://dev410931.service-now.com`).

### Technology Matrix

| Layer | Technology | Specification / Version |
| :--- | :--- | :--- |
| **Language** | Java | `Java 21 LTS` (compiled with `--release 21`) |
| **Framework** | Spring Boot | `Spring Boot 3.3.5` (Spring 6.1.x) |
| **HTTP Engine** | Apache HttpClient 5 | Connection pooling, persistent keep-alive, custom timeouts |
| **REST Abstraction** | Spring 6 `RestClient` | Non-blocking fluent API with request interceptors |
| **Authentication** | OAuth 2.0 | `client_credentials` grant with proactive caching & 401 recovery |
| **Validation** | Jakarta Bean Validation | `@Valid`, `@NotBlank`, `@NotEmpty` constraints |
| **Operational Health** | Spring Boot Actuator | Custom `ServiceNowHealthIndicator` under `/actuator/health` |
| **Target Platform** | ServiceNow Cloud | Washington DC / Xanadu Release Developer Instance (`dev410931`) |
| **Target Database** | PostgreSQL | Audit trail persistence (Phase 9) |

---

## 2. High-Level System Architecture

```mermaid
flowchart TD
    Client["API Consumer / Frontend / Postman"] -->|HTTP / JSON| ControllerLayer["Spring Boot RestControllers (/api/v1/*)"]
    
    subgraph SpringBootApp["Spring Boot Integration Application"]
        ControllerLayer --> ServiceLayer["Service Layer (Domain Logic & Validation)"]
        ServiceLayer --> RestClientModule["ServiceNowRestClient Bean"]
        
        subgraph SecurityModule["Security & Authentication"]
            TokenService["OAuthTokenServiceImpl (Double-Checked Lock)"]
            TokenCache["In-Memory CachedAccessToken (60s Safety Margin)"]
            Interceptor["OAuthClientHttpRequestInterceptor"]
            TokenService <--> TokenCache
            Interceptor -->|Inject Bearer Token| RestClientModule
            Interceptor -->|Evict on 401| TokenService
        end
        
        subgraph AuditModule["Audit & Monitoring"]
            AuditService["AuditServiceImpl (Ring Buffer & Counters)"]
            HealthIndicator["ServiceNowHealthIndicator (/actuator/health)"]
            ServiceLayer -.->|Record Metrics| AuditService
        end
    end
    
    RestClientModule -->|OAuth 2.0 Token Req| SNOAuth["ServiceNow OAuth (/oauth_token.do)"]
    RestClientModule -->|Authenticated REST| SNTableAPI["ServiceNow Table API (/api/now/table/*)"]
    RestClientModule -->|Batch Data Import| SNImportSet["ServiceNow Import Set API (/api/now/import/*)"]
    RestClientModule -->|Catalog Item Order| SNCatalogAPI["ServiceNow Service Catalog API (/api/sn_sc/*)"]
```

---

## 3. ServiceNow Platform Setup

### 3.1 OAuth Application Registry Configuration
To allow client credentials authorization, an Application Registry entity must be configured in ServiceNow:

1. **Navigation:** Log in to `https://dev410931.service-now.com/now` and navigate to `System OAuth > Application Registry` (or enter `sys_oauth_entity.list` in filter navigator).
2. Click **New** -> Select **"Create an OAuth API endpoint for external clients"**.
3. **Field Mapping:**
   - **Name:** `Enterprise ITSM Integration`
   - **Client ID:** *(Auto-generated upon save, e.g., `itsm_integration_client`)*
   - **Client Secret:** *(Auto-generated or custom; copy and secure immediately)*
   - **Access Token Lifespan:** `1800` seconds (30 minutes)
   - **Refresh Token Lifespan:** `8640000` seconds (100 days)
   - **Active:** `true` (checked)
4. Save and configure environment variables in your deployment.

---

## 4. Spring Boot Package Architecture

The codebase follows enterprise Clean Architecture principles, ensuring that HTTP and OAuth logic never leaks into controllers:

```
src/main/java/com/servicenow/itsm/
├── ServiceNowItsmPlatformApplication.java   # Spring Boot bootstrap & properties enabler
├── config/
│   ├── ServiceNowProperties.java             # Type-safe @ConfigurationProperties (servicenow.*)
│   ├── HttpClientConfig.java                 # Apache HttpClient 5 pool & unauthenticated RestClient
│   └── RestClientConfig.java                 # Primary authenticated RestClient with interceptor
├── security/
│   └── OAuthClientHttpRequestInterceptor.java   # Injects Authorization header & catches 401
├── authentication/
│   ├── controller/AuthController.java         # /api/v1/auth (status, token refresh, verify)
│   ├── dto/OAuthTokenResponse.java            # Deserializer for /oauth_token.do response
│   ├── dto/TokenStatusResponse.java           # Safe masked metadata DTO
│   ├── model/CachedAccessToken.java           # Atomic token holder with safety-margin expiry
│   └── service/OAuthTokenService[Impl].java   # Thread-safe double-checked locking token service
├── client/
│   ├── ServiceNowRestClient.java             # Unified HTTP executor (GET, POST, PATCH, PUT, DELETE)
│   └── ServiceNowTableResponse.java          # Generic wrapper for ServiceNow {"result": T} responses
├── exception/
│   ├── ServiceNowApiException.java           # Base exception with HTTP status & raw body
│   ├── ServiceNowAuthException.java          # Authentication failure domain exception
│   ├── ErrorResponse.java                    # RFC-7807 structured JSON error payload
│   └── GlobalExceptionHandler.java           # Centralized @RestControllerAdvice
├── monitoring/
│   └── ServiceNowHealthIndicator.java        # Spring Boot Actuator /actuator/health indicator
├── incident/
│   ├── controller/IncidentController.java     # /api/v1/incidents
│   ├── dto/CreateIncidentRequest.java
│   ├── dto/UpdateIncidentRequest.java
│   ├── dto/IncidentResponse.java
│   ├── dto/IncidentQueryCriteria.java
│   └── service/IncidentService[Impl].java
├── change/
│   ├── controller/ChangeController.java       # /api/v1/changes
│   ├── dto/CreateChangeRequest.java
│   ├── dto/ChangeResponse.java
│   └── service/ChangeService[Impl].java
├── majorincident/
│   ├── controller/MajorIncidentController.java# /api/v1/major-incidents
│   ├── dto/MajorIncidentEscalationRequest.java
│   ├── dto/MajorIncidentResponse.java
│   └── service/MajorIncidentService[Impl].java
├── catalog/
│   ├── controller/CatalogController.java      # /api/v1/catalog
│   ├── dto/CatalogOrderRequest.java
│   ├── dto/CatalogOrderResponse.java
│   └── service/CatalogService[Impl].java
├── staging/
│   ├── controller/StagingController.java      # /api/v1/staging
│   ├── dto/ImportSetBatchRequest.java
│   ├── dto/ImportSetBatchResponse.java
│   └── service/StagingService[Impl].java
└── audit/
    ├── controller/AuditController.java        # /api/v1/audit
    ├── dto/AuditLogEntry.java
    └── service/AuditService[Impl].java
```

---

## 5. Functional Modules & Endpoint Reference

### 5.1 Authentication & Token Lifecycle Management (`/api/v1/auth`)

Handles OAuth 2.0 Client Credentials flow against `/oauth_token.do`:
- **Thread-Safety:** Uses a `ReentrantLock` with the double-checked locking pattern to eliminate the thundering herd problem during concurrent requests.
- **Proactive Expiry Margin:** Automatically refreshes tokens if the remaining lifetime is within 60 seconds (`tokenSafetyMarginSeconds: 60`).
- **Resilience:** If ServiceNow returns `401 Unauthorized`, `OAuthClientHttpRequestInterceptor` invalidates the cached token so the subsequent attempt acquires a fresh token.

| Method | Endpoint | Description |
| :---: | :--- | :--- |
| `GET` | `/api/v1/auth/status` | Inspects current token validity, expiration timestamp, and masked token. |
| `POST` | `/api/v1/auth/token` | Explicitly requests and caches a fresh OAuth token from ServiceNow. |
| `GET` | `/api/v1/auth/verify` | Executes an end-to-end ping against `/api/now/table/incident?sysparm_limit=1` to verify connectivity. |

#### Verify Output Example (`GET /api/v1/auth/verify`)
```json
{
  "status": "CONNECTED",
  "instance": "https://dev410931.service-now.com",
  "authentication": "OAuth 2.0 Bearer Token Verified",
  "maskedToken": "08f7...a9b2",
  "sampleApiResponse": "{\"result\":[{\"number\":\"INC0000001\",\"sys_id\":\"...\"}]}"
}
```

---

### 5.2 Incident Management (`/api/v1/incidents`)

Provides full CRUD and lifecycle management across ServiceNow's native Incident table (`incident`).

| Method | Endpoint | Description |
| :---: | :--- | :--- |
| `POST` | `/api/v1/incidents` | Creates a new Incident in ServiceNow. Returns `201 Created`. |
| `GET` | `/api/v1/incidents/{id}` | Retrieves Incident by either `sys_id` (32 hex characters) or Incident `number` (e.g. `INC0010001`). |
| `GET` | `/api/v1/incidents` | Searches incidents with ServiceNow encoded query parameters (`state`, `priority`, `category`, `limit`, `offset`). |
| `PATCH` | `/api/v1/incidents/{id}` | Updates incident fields, severity, or appends journal fields (`work_notes`, `comments`). |
| `POST` | `/api/v1/incidents/{id}/resolve` | Sets incident state to **6 (Resolved)** with mandatory `close_code` and `close_notes`. |
| `POST` | `/api/v1/incidents/{id}/close` | Transitions incident to terminal state **7 (Closed)**. |

#### Create Incident Request Payload
```json
{
  "short_description": "Database connection pool exhaustion on payment gateway",
  "description": "Observed frequent HTTP 504 gateway timeouts during end-of-day batch settlement.",
  "category": "network",
  "urgency": "2",
  "impact": "2",
  "correlation_id": "EXT-INC-8891",
  "comments": "Created via Spring Boot ITSM Integration Platform"
}
```

#### Incident Lifecycle State Machine
```mermaid
stateDiagram-v2
    [*] --> New: 1 - New
    New --> InProgress: 2 - In Progress
    InProgress --> OnHold: 3 - On Hold
    OnHold --> InProgress: Resume Work
    InProgress --> Resolved: 6 - Resolved (POST /resolve)
    Resolved --> Closed: 7 - Closed (POST /close)
    Closed --> [*]
```

---

### 5.3 Change Management (`/api/v1/changes`)

Manages ITIL Change Requests (`change_request` table) supporting Normal, Standard, and Emergency change tracks.

| Method | Endpoint | Description |
| :---: | :--- | :--- |
| `POST` | `/api/v1/changes` | Submits a Change Request with implementation, risk, test, and backout plans. Returns `201 Created`. |
| `GET` | `/api/v1/changes/{id}` | Retrieves Change Request details and current approval status by `sys_id` or `number`. |
| `GET` | `/api/v1/changes` | Filters change requests by `type` (normal, standard, emergency) and `state`. |
| `PATCH` | `/api/v1/changes/{id}` | Updates change phases, work notes, or approval state. |

#### Submit Change Request Payload
```json
{
  "short_description": "Upgrade PostgreSQL Production Cluster to v16.3",
  "description": "Routine security and performance patch upgrade for high-availability cluster.",
  "type": "normal",
  "risk": "moderate",
  "impact": "2",
  "priority": "3",
  "justification": "Compliance with quarterly security patch schedule and CVE remediation.",
  "implementation_plan": "1. Failover to standby replica\n2. Upgrade primary node\n3. Verify replication stream\n4. Rebalance connections",
  "backout_plan": "Revert DNS CNAME to replica snapshot if latency exceeds 50ms for > 5 minutes.",
  "test_plan": "Execute synthetic regression suite against staging instance before DNS cutover."
}
```

---

### 5.4 Major Incident Management (`/api/v1/major-incidents`)

Handles High-Priority (P1/P2) escalation protocols, Incident Commander assignment, war room bridge coordination, and stakeholder communications.

| Method | Endpoint | Description |
| :---: | :--- | :--- |
| `POST` | `/api/v1/major-incidents/escalate` | Escalates an existing Incident to a P1 Major Incident, sets `urgency=1`, `impact=1`, `priority=1`, and `major_incident_state=accepted`. |
| `GET` | `/api/v1/major-incidents` | Lists all active Priority 1 Major Incidents. |
| `POST` | `/api/v1/major-incidents/{id}/demote` | Demotes / cancels Major Incident status once the core business impact is stabilized. |

#### Major Incident Escalation Payload
```json
{
  "incident_id": "b8f2d01147a22110e0ef863fbe961912",
  "business_impact": "Complete customer checkout outage across US-East and EU-West regions. Estimated revenue loss: $50,000/minute.",
  "escalation_reason": "P1 SLA breach risk: Core transaction database unresponsive for > 15 minutes.",
  "war_room_url": "https://meet.enterprise.internal/major-incident-warroom-sev1",
  "incident_commander": "Lead Site Reliability Engineer"
}
```

---

### 5.5 Service Catalog Integration (`/api/v1/catalog`)

Enables external ordering of Service Catalog items (e.g. Virtual Machine provisioning, developer access, standard requests) and tracking fulfillment through Requested Items (`sc_req_item`).

| Method | Endpoint | Description |
| :---: | :--- | :--- |
| `POST` | `/api/v1/catalog/order` | Submits a request order with item variables (`variables: {}`) and quantity. |
| `GET` | `/api/v1/catalog/requests/{id}` | Queries fulfillment stage, approval state, and progress of an ordered catalog item (`RITM`). |

#### Order Catalog Item Payload
```json
{
  "cat_item_id": "060f380247410200e0ef863fbe961964",
  "requested_for": "admin",
  "quantity": 1,
  "variables": {
    "os": "Ubuntu Linux 22.04 LTS",
    "cpu_cores": "8",
    "ram_gb": "32",
    "disk_gb": "250",
    "environment": "Production",
    "business_justification": "Node expansion for high-throughput batch worker service"
  }
}
```

---

### 5.6 Staging Tables & Batch Import Sets (`/api/v1/staging`)

Designed for high-throughput batch data ingestion. Records are posted directly to a ServiceNow Staging / Import Set table (`/api/now/import/{staging_table_name}`), triggering automated ServiceNow Transform Maps for source-to-target mapping, coalescing, and validation.

| Method | Endpoint | Description |
| :---: | :--- | :--- |
| `POST` | `/api/v1/staging/import` | Ingests a batch of heterogeneous records into the specified staging table. Returns processing stats (`totalSubmitted`, `successCount`, `errorCount`). |

#### Batch Import Set Payload
```json
{
  "staging_table": "u_imp_incident_batch",
  "records": [
    {
      "u_short_description": "Batch Alert 101: Disk capacity threshold > 90% on svr-prod-db-01",
      "u_urgency": "2",
      "u_impact": "2",
      "u_category": "hardware",
      "u_correlation_id": "SYNTH-DISK-101"
    },
    {
      "u_short_description": "Batch Alert 102: TLS Certificate expires in 72 hours on api-edge-03",
      "u_urgency": "3",
      "u_impact": "2",
      "u_category": "security",
      "u_correlation_id": "SYNTH-SEC-102"
    }
  ]
}
```

---

### 5.7 Integration Audit & Operational Health (`/api/v1/audit`)

Maintains an in-memory ring-buffer capturing the telemetry of all integration operations (execution latency, status codes, action names, entity IDs). Ready for persistence in PostgreSQL in Phase 9.

| Method | Endpoint | Description |
| :---: | :--- | :--- |
| `GET` | `/api/v1/audit/logs` | Fetches the most recent `N` audit trail records with execution timestamps and durations. |
| `GET` | `/api/v1/audit/stats` | Aggregated operational metrics (total operations, success count, failure count, success rate %). |
| `GET` | `/actuator/health` | Spring Boot Actuator endpoint reporting deep health details on ServiceNow connectivity and token status. |

#### Sample Audit Statistics Output (`GET /api/v1/audit/stats`)
```json
{
  "totalOperations": 154,
  "successfulOperations": 152,
  "failedOperations": 2,
  "successRatePercent": 98.7,
  "bufferedEntries": 154
}
```

---

## 6. How to Run & Test

### 6.1 Configuration via Environment Variables

All sensitive values are externalized via `application.yml`:

```powershell
# Set ServiceNow OAuth credentials in your PowerShell session
$env:SERVICENOW_BASE_URL="https://dev410931.service-now.com"
$env:SERVICENOW_CLIENT_ID="<your_client_id_from_application_registry>"
$env:SERVICENOW_CLIENT_SECRET="<your_client_secret_from_application_registry>"
$env:SERVICENOW_GRANT_TYPE="client_credentials"

# Run the Spring Boot application
cd F:\Servicenow\servicenowDemo\servicenowDemo
mvn spring-boot:run
```

### 6.2 Postman Test Execution

1. Open **Postman** -> **Import**.
2. Select:
   - Collection: [`src/main/resources/ServiceNow_ITSM_Platform_Phase1.postman_collection.json`](file:///F:/Servicenow/servicenowDemo/servicenowDemo/src/main/resources/ServiceNow_ITSM_Platform_Phase1.postman_collection.json)
   - Environment: [`src/main/resources/ServiceNow_Local_Dev.postman_environment.json`](file:///F:/Servicenow/servicenowDemo/servicenowDemo/src/main/resources/ServiceNow_Local_Dev.postman_environment.json)
3. Set your `clientId` and `clientSecret` in the Postman Environment.
4. Execute the requests sequentially:
   - `01. Authentication > 1.3 Acquire Token`
   - `02. Incident Management > 2.1 Create Incident` (automatically populates `{{incidentSysId}}` and `{{incidentNumber}}`)
   - `02. Incident Management > 2.2 Get Incident by SysId`
   - `02. Incident Management > 2.5 Update Incident`
   - `02. Incident Management > 2.6 Resolve Incident`
   - `04. Major Incident Management > 4.1 Escalate Incident`

---

## 7. Implementation Roadmap & Phase Status

| Phase | Description | Status |
| :---: | :--- | :---: |
| **Phase 1** | Local environment inspection, Spring Boot 3 scaffold, OAuth 2.0 Client Credentials token management, Actuator health. | **Complete** |
| **Phase 2** | Incident Management CRUD, query parameters, state transitions (Resolve/Close), Postman testing. | **Complete** |
| **Phase 3** | ServiceNow scoped application, custom tables, Script Includes, and Business Rules. | *Next* |
| **Phase 4** | Flow Designer automated routing, P1/P2 escalation subflows, and email/Slack notifications. | *Upcoming* |
| **Phase 5** | Change Management risk calculation, CAB approval workflows, and emergency changes. | *Upcoming* |
| **Phase 6** | Record Producers, Service Catalog fulfillment, and variable cascades. | *Upcoming* |
| **Phase 7** | Staging tables, Import Sets, Transform Maps, and coalescing logic. | *Upcoming* |
| **Phase 8** | Remote Tables and Scripted REST integrations for bi-directional sync. | *Upcoming* |
| **Phase 9** | PostgreSQL audit persistence, idempotency keys, circuit breakers, and retry policies. | *Upcoming* |
| **Phase 10** | Multi-stage Docker containerization, Docker Compose, and end-to-end integration tests. | *Upcoming* |
