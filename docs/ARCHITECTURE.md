# Architecture: lifecycled

Seven views. All diagrams are Mermaid (render natively on GitHub; open `diagrams.html` offline-friendly in any browser).

## 1. System context
```mermaid
flowchart LR
  subgraph Sources["Systems of record"]
    CL[Cloud inventory<br/>AWS / Azure / GCP]
    CM[CMDB / ITAM]
    IAM[IAM / HR leavers]
    SaaS[SaaS admin APIs]
    ML[Mainframe / batch schedulers]
  end
  subgraph LC["lifecycled (this system)"]
    API[REST API + RBAC]
    ENG[Rules + Workflow engine]
    DB[(SQLite/WAL<br/>state + audit chain)]
  end
  subgraph Humans
    OWN[Resource owner]
    APR[Approvers x2]
    AUD[Audit / Compliance]
    EXE[C-suite dashboards]
  end
  EX[Executor webhook<br/>ServiceNow / AWX / Lambda]
  Sources -->|connectors: json csv http| ENG
  ENG <--> DB
  API <--> ENG
  OWN -->|object / exception| API
  APR -->|approve / reject| API
  AUD -->|verify audit, evidence| API
  EXE -->|/report /metrics| API
  ENG -->|NOTIFY QUARANTINE SNAPSHOT DELETE| EX
  EX -->|acts on| Sources
```

## 2. Components
```mermaid
flowchart TB
  C[connectors.py<br/>file / csv / http] --> S[service.Lifecycle]
  R[rules.py<br/>loads 55 policy packs] --> S
  S --> P[engine.build_plan<br/>guardrails + step ladder]
  S --> ST[(store.py<br/>resources findings approvals audit)]
  S --> X{executor}
  X --> D[DryRun]
  X --> W[Webhook]
  A[api.py<br/>token RBAC] --> S
  M[__main__<br/>scheduler loop] --> C
  M --> S
  M --> A
  ST --> V[Audit verify<br/>sha256 chain]
```

## 3. Finding state machine
```mermaid
stateDiagram-v2
  [*] --> OPEN: scan matches rule
  [*] --> BLOCKED: legal hold at detection
  OPEN --> AWAITING_APPROVAL: reached DELETE step, approvals short
  AWAITING_APPROVAL --> OPEN: approvals met
  OPEN --> EXCEPTION: owner objects
  EXCEPTION --> OPEN: exception expires
  OPEN --> BLOCKED: legal hold appears
  AWAITING_APPROVAL --> BLOCKED: legal hold appears
  OPEN --> CANCELLED: resource recovered or gone
  AWAITING_APPROVAL --> CANCELLED: rejected or recovered
  OPEN --> FAILED: executor error
  OPEN --> COMPLETED: all steps real
  OPEN --> DRY_RUN_COMPLETE: not armed / dry executor
  COMPLETED --> [*]
  DRY_RUN_COMPLETE --> [*]
  CANCELLED --> [*]
```

## 4. Decision flow: guardrails on every tick
```mermaid
flowchart TD
  A([tick]) --> B{resource still exists?}
  B -- no --> X1[CANCELLED]
  B -- yes --> C{legal hold?}
  C -- yes --> X2[BLOCKED + audit]
  C -- no --> D{still matches rule?}
  D -- no --> X3[CANCELLED: recovered]
  D -- yes --> E{grace / wait elapsed?}
  E -- no --> Z([wait])
  E -- yes --> F{next step = DELETE?}
  F -- no --> G[execute step + audit] --> H{more steps?}
  F -- yes --> I{distinct approvals >= required?}
  I -- no --> J[AWAITING_APPROVAL] --> Z
  I -- yes --> K{armed AND real executor?}
  K -- no --> L[record DRY_RUN, mark dry]
  K -- yes --> G
  L --> H
  H -- yes --> E
  H -- no --> M[issue disposal certificate] --> N([COMPLETED or DRY_RUN_COMPLETE])
```

## 5. Approval sequence (production asset)
```mermaid
sequenceDiagram
  autonumber
  participant Sch as Scheduler
  participant Eng as Engine
  participant Own as Owner
  participant Ex as Executor
  participant A1 as Approver 1
  participant A2 as Approver 2
  participant Aud as Audit chain
  Sch->>Eng: ingest + scan + tick
  Eng->>Aud: FLAGGED
  Eng->>Ex: NOTIFY_OWNER
  Ex-->>Own: email / ticket
  Note over Eng: grace period (14d, +14d if referenced)
  Eng->>Ex: QUARANTINE (reversible)
  Eng->>Ex: SNAPSHOT_AND_VERIFY
  Note over Eng: quarantine window (30d)
  Eng->>Eng: DELETE step: approvals 0/2 -> AWAITING_APPROVAL
  A1->>Eng: POST approve (owner rejected: separation of duties)
  A2->>Eng: POST approve
  Eng->>Ex: DELETE (only if armed)
  Eng->>Aud: certificate sha256 over evidence
```

## 6. Data model
```mermaid
erDiagram
  RESOURCES ||--o{ FINDINGS : "matched by rule"
  FINDINGS ||--o{ APPROVALS : "needs N distinct"
  FINDINGS ||--o{ AUDIT : "every event"
  RESOURCES {
    text id PK
    json body
    text source
    real seen
  }
  FINDINGS {
    int id PK
    text rule
    text resource
    text state
    int step
    real step_started
    json plan
    real created
  }
  APPROVALS {
    int finding PK
    text approver PK
    text decision
    real ts
  }
  AUDIT {
    int seq PK
    json body
    text hash "sha256 of body, chained via prev"
  }
```

## 7. Deployment and trust boundaries
```mermaid
flowchart LR
  subgraph Corp["Corporate network"]
    subgraph Pod["Container (non-root)"]
      L[lifecycled :8080]
      V[(volume /data)]
    end
    GW[API gateway / mTLS / SSO proxy]
    PR[Prometheus] -->|/metrics| GW
    SIEM[SIEM] -->|audit export| GW
  end
  U[Users] --> GW --> L
  L --- V
  L -->|HTTPS + bearer| EXT[Executor service<br/>holds cloud credentials]
  L -.->|read-only inventory| INV[Inventory sources]
  classDef sec fill:#fde,stroke:#a33
  class EXT sec
```
**Principle:** lifecycled never holds cloud credentials. Only the executor does, so the decision system and the privileged actor are separate trust domains.
