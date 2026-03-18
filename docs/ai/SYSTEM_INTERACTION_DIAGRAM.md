# Ardtire Platform — System Interaction Diagram

Version: 1.0  
Status: Reference Architecture Diagram Document

This document provides visual and semi-visual diagrams of the Ardtire Platform architecture.

It is intended to make the system easier to understand for:

- engineers
- architects
- operators
- reviewers
- AI tools

This document complements:

- `docs/architecture/MASTER_ARCHITECTURE.md`
- `docs/architecture/overview.md`
- `docs/architecture/system-boundaries.md`
- `docs/architecture/integration-manifest.md`

---

# 1. Purpose

This document shows:

- overall system topology
- ownership boundaries
- request and data flows
- authentication flows
- governance lifecycle flows
- publication flows
- local development topology
- deployment topology

Where the architecture docs explain the system in prose, this document explains it through diagrams.

---

# 2. System Topology

## 2.1 High-Level Platform Topology

```text
                           ┌───────────────────────┐
                           │       Keycloak        │
                           │  Identity Provider    │
                           └───────────┬───────────┘
                                       │
                                       │ OIDC / SSO
                                       │
         ┌─────────────────────────────┼─────────────────────────────┐
         │                             │                             │
         ▼                             ▼                             ▼
┌───────────────────┐      ┌───────────────────┐        ┌───────────────────┐
│     apps/web      │      │     apps/cms      │        │      Decidim      │
│ Public + Member + │      │  Editorial CMS    │        │ Civic Participation│
│ Staff/Admin UI    │      │                   │        │                   │
└─────────┬─────────┘      └─────────┬─────────┘        └─────────┬─────────┘
          │                          │                            │
          │                          │                            │
          │                          │                            │
          ▼                          ▼                            ▼
┌────────────────────────────────────────────────────────────────────────────┐
│                         services/governance-api                           │
│          Constitution • Proposals • Ballots • Ratification • Members      │
└───────────────────────────────┬────────────────────────────────────────────┘
                                │
                                │
              ┌─────────────────┼─────────────────┐
              │                 │                 │
              ▼                 ▼                 ▼
   ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
   │ Governance DB    │  │ services/workers │  │ Search / Indexer │
   │ PostgreSQL       │  │ Async jobs       │  │ Derived indexes  │
   └──────────────────┘  └──────────────────┘  └──────────────────┘
````

---

## 2.2 System Ownership Map

```text
+----------------------+----------------------------------------------+
| System               | Canonical Ownership                          |
+----------------------+----------------------------------------------+
| Governance API       | Constitution, proposals, ballots, members,  |
|                      | ratification, audit                          |
+----------------------+----------------------------------------------+
| CMS                  | Pages, news, publications, events, offices, |
|                      | committees, media metadata                   |
+----------------------+----------------------------------------------+
| Keycloak             | Authentication, sessions, OIDC identity     |
+----------------------+----------------------------------------------+
| Decidim              | Civic participation content                 |
+----------------------+----------------------------------------------+
| Search               | Search indexes only (derived data)          |
+----------------------+----------------------------------------------+
| Web App              | No canonical persistent institutional data  |
+----------------------+----------------------------------------------+
```

---

# 3. Request Flows

## 3.1 Public Constitution Read Flow

```text
User Browser
    │
    │ GET /constitution
    ▼
apps/web
    │
    │ GET /api/v1/constitution/current
    ▼
services/governance-api
    │
    │ query current version + sections
    ▼
Governance PostgreSQL
    │
    ▼
services/governance-api
    │
    ▼
apps/web
    │ render constitution page
    ▼
User Browser
```

---

## 3.2 Public CMS Page Read Flow

```text
User Browser
    │
    │ GET /about
    ▼
apps/web
    │
    │ GET CMS content
    ▼
apps/cms
    │
    │ query page content
    ▼
CMS PostgreSQL
    │
    ▼
apps/cms
    │
    ▼
apps/web
    │ render editorial page
    ▼
User Browser
```

---

## 3.3 Proposal Detail Read Flow

```text
User Browser
    │
    │ GET /proposals/{proposalId}
    ▼
apps/web
    │
    │ GET /api/v1/proposals/{proposalId}
    ▼
services/governance-api
    │
    │ query proposal + revisions + amendment operations
    ▼
Governance PostgreSQL
    │
    ▼
services/governance-api
    │
    ▼
apps/web
    │ render proposal detail
    ▼
User Browser
```

---

# 4. Authentication Flow

## 4.1 Web Login Flow (OIDC)

```text
User
 │
 │ clicks "Login"
 ▼
apps/web
 │
 │ redirect to Keycloak authorize endpoint
 ▼
Keycloak
 │
 │ user authenticates
 ▼
Keycloak
 │
 │ redirect with authorization code
 ▼
apps/web /auth/callback
 │
 │ exchange code / establish session
 ▼
apps/web
 │
 │ optional user lookup / provisioning
 ▼
services/governance-api
 │
 │ map keycloak subject to local user/member
 ▼
Governance PostgreSQL
 │
 ▼
apps/web
 │
 │ redirect to intended route
 ▼
User
```

---

## 4.2 Authenticated API Request Flow

```text
User Browser
    │
    │ request protected action
    ▼
apps/web
    │
    │ send authenticated request
    ▼
services/governance-api
    │
    │ validate Keycloak token / session context
    │ validate authorization rules
    ▼
Governance PostgreSQL
    │
    ▼
services/governance-api
    │ return allowed or denied result
    ▼
apps/web
    │
    ▼
User Browser
```

---

## 4.3 SSO Across Systems

```text
          ┌──────────────┐
          │   Keycloak   │
          └──────┬───────┘
                 │
      ┌──────────┼──────────┐
      │          │          │
      ▼          ▼          ▼
  apps/web    apps/cms   Decidim
      │          │          │
      └──── shared user identity ────┘
```

Key point:

* authentication is shared
* business authorization is not shared automatically

---

# 5. Governance Lifecycle Diagrams

## 5.1 Proposal Lifecycle

```text
Draft
  │
  ├─ author edits
  │
  ▼
Submitted
  │
  ├─ institutional intake
  ▼
Under Review
  │
  ├─ validity checks
  ├─ amendment target checks
  ├─ procedural review
  │
  ├──────────────┐
  ▼              ▼
Admissible     Rejected
  │
  ├─ ballot created
  ▼
Scheduled for Vote
  │
  ▼
Ballot Open
  │
  ▼
Ballot Closed
  │
  ▼
Certified Result
  │
  ├──────────────┐
  ▼              ▼
Ratified       Rejected
  │
  ▼
Constitution Materialized
  │
  ▼
Promulgated / Published
```

---

## 5.2 Ballot Lifecycle

```text
Draft
  │
  ▼
Scheduled
  │
  ▼
Open
  │
  ├─ members vote
  │
  ▼
Closed
  │
  ├─ count votes
  ├─ verify quorum
  ├─ verify threshold
  │
  ├──────────────┐
  ▼              ▼
Certified       Void
```

---

## 5.3 Ratification to Constitutional Update

```text
Certified Ballot Result
      │
      ▼
Ratification Event Created
      │
      ▼
Load Current Effective Constitution
      │
      ▼
Apply Amendment Operations
      │
      ▼
Validate New Version
      │
      ▼
Create New Constitutional Version
      │
      ▼
Publish / Promulgate
      │
      ▼
Mark Effective
      │
      ▼
Archive Previous Effective Version
```

---

# 6. Constitutional Versioning Flow

## 6.1 Canonical Version Materialization

```text
Current Effective Version
        │
        │ + ratified amendment operations
        ▼
Materialization Engine
        │
        ├─ insert section
        ├─ replace section
        ├─ delete section
        ├─ reorder if allowed
        │
        ▼
Candidate New Version
        │
        ├─ structural validation
        ├─ numbering validation
        ├─ required section checks
        ▼
Stored Constitutional Version
        │
        ▼
Effective Constitutional Version
```

---

## 6.2 Constitutional History Chain

```text
Version 1 ──► Version 2 ──► Version 3 ──► Version 4
   │            │             │             │
   │            │             │             │
 ratified     ratified      ratified      current
 proposal     proposal      proposal      effective
```

Rules:

* one effective version
* historical versions remain immutable
* each version must be traceable to ratification

---

# 7. Publication Flow

## 7.1 Governance Publication Pipeline

```text
Governance Event
   │
   ├─ ballot certified
   ├─ ratification created
   ├─ constitution version effective
   ▼
Governance API
   │
   ├─ canonical record stored
   ├─ audit record created
   ▼
Publication Trigger
   │
   ├─ CMS notice reference (optional/presentation)
   ├─ web revalidation
   ├─ search reindex
   ▼
Public Website Updated
```

---

## 7.2 Gazette / Official Notice Pattern

```text
Canonical Governance Record
        │
        ▼
Publication Mapping Layer
        │
        ▼
Gazette Entry / Official Notice
        │
        ▼
CMS Presentation + Web Route + Search Index
```

Important rule:

* governance record remains canonical
* gazette/publication layer is presentation and dissemination

---

# 8. Search Indexing Flow

## 8.1 Governance Indexing

```text
Governance Record Changed
    │
    ├─ proposal updated
    ├─ ballot certified
    ├─ constitution version effective
    ▼
services/workers
    │
    ├─ transform record into search document
    ▼
Search Engine
    │
    ▼
Public Search Results
```

---

## 8.2 CMS Indexing

```text
CMS Content Published
    │
    ├─ page
    ├─ news
    ├─ publication
    ├─ event
    ▼
CMS Hook / Worker Trigger
    │
    ▼
services/workers
    │
    ▼
Search Engine
    │
    ▼
Public Search Results
```

---

# 9. Staff / Admin Interaction Flows

## 9.1 Membership Application Review

```text
Authenticated Staff User
      │
      ▼
apps/web /staff/applications/{id}
      │
      ▼
services/governance-api
      │
      ├─ validate staff permissions
      ├─ load application
      │
      ├──────────────┐
      ▼              ▼
Approve          Reject
      │              │
      ▼              ▼
Create Member     Update Application Status
      │              │
      └──────► Audit Log ◄──────┘
```

---

## 9.2 Ballot Certification Flow

```text
Staff User
   │
   ▼
apps/web /staff/constitutional/ballots/{id}/certify
   │
   ▼
services/governance-api
   │
   ├─ ensure ballot closed
   ├─ count votes
   ├─ verify quorum
   ├─ verify threshold
   ├─ persist result
   ├─ mark certified
   └─ write audit log
   ▼
Certified Ballot Result
```

---

## 9.3 Promulgation Flow

```text
Staff / Officer
   │
   ▼
Promulgation Queue
   │
   ▼
Ratification Detail
   │
   ▼
Promulgate
   │
   ▼
Governance API
   │
   ├─ materialize new constitutional version
   ├─ mark effective
   ├─ publish notice
   ├─ trigger indexing/revalidation
   └─ audit action
```

---

# 10. Local Development Topology

## 10.1 Local Stack

```text
┌──────────────────────┐
│   apps/web :3000     │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ governance-api :4000 │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ PostgreSQL           │
│ governance db        │
└──────────────────────┘

┌──────────────────────┐
│ apps/cms :3003       │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ PostgreSQL           │
│ cms db               │
└──────────────────────┘

┌──────────────────────┐
│ Keycloak :8080       │
└──────────────────────┘

Optional:
┌──────────────────────┐
│ Search :7700         │
└──────────────────────┘
```

---

## 10.2 Local Auth Flow

```text
localhost:3000
   │
   ▼
localhost:8080 (Keycloak)
   │
   ▼
localhost:3000/auth/callback
```

---

# 11. Production Topology

## 11.1 Production Service Layout

```text
                Internet
                    │
                    ▼
            Reverse Proxy / Gateway
                    │
     ┌──────────────┼──────────────┬──────────────┐
     │              │              │              │
     ▼              ▼              ▼              ▼
apps/web      governance-api    apps/cms      Keycloak
     │              │              │              │
     └──────────────┼──────────────┴───────┐      │
                    ▼                      ▼      ▼
               Governance DB            CMS DB   IdP Store
                    │
                    ▼
                 Workers
                    │
                    ▼
                 Search
```

---

## 11.2 Public Domains (Example)

```text
www.ardtiresociety.org      → apps/web
cms.ardtiresociety.org      → apps/cms
id.ardtiresociety.org       → Keycloak
gov.ardtiresociety.org      → Decidim
api.ardtiresociety.org      → governance-api
```

---

# 12. Package Interaction Diagram

## 12.1 Shared Package Flow

```text
packages/config
packages/contracts
packages/auth
packages/shared
packages/governance-sdk
packages/ui
        │
        ├─────────► apps/web
        ├─────────► services/governance-api
        └─────────► apps/cms (where appropriate)
```

Rules:

* apps may depend on packages
* apps must not depend on service internals
* service-to-service logic should occur through contracts and APIs

---

# 13. Repository Build Order Diagram

```text
Root Setup
   │
   ▼
Architecture Docs
   │
   ▼
Shared Packages
   │
   ▼
Governance API
   │
   ▼
Web App
   │
   ▼
CMS
   │
   ▼
Infra
   │
   ▼
Workers
   │
   ▼
CI/CD + ADR
```

This reflects the specification-first implementation strategy.

---

# 14. Security Boundary Diagram

```text
User
 │
 ▼
Keycloak Authentication Boundary
 │
 ▼
Web Session / Token Boundary
 │
 ▼
Governance API Authorization Boundary
 │
 ├─ membership check
 ├─ role check
 ├─ ownership check
 ├─ lifecycle check
 ▼
Governance Data Boundary
```

Important distinction:

* Keycloak proves identity
* Governance API decides institutional permissions

---

# 15. Canonical vs Derived Data Diagram

```text
Canonical Sources
 ├─ Governance API DB
 ├─ CMS DB
 ├─ Keycloak
 └─ Decidim

Derived Systems
 ├─ Search index
 ├─ Public summaries
 ├─ Cached route payloads
 └─ Revalidated page output
```

Rule:

* derived systems may be rebuilt
* canonical systems must be preserved

---

# 16. Reading Order for Engineers

Recommended order for understanding the platform:

1. `docs/architecture/MASTER_ARCHITECTURE.md`
2. `docs/architecture/overview.md`
3. `docs/architecture/system-boundaries.md`
4. `docs/architecture/auth-keycloak.md`
5. `docs/architecture/governance-api.md`
6. `docs/architecture/web.md`
7. `docs/data/database-entity-manifest.md`
8. governance docs
9. runbooks

---

# 17. Summary

These diagrams show the platform as:

* a modular monorepo
* a governance-first institutional backend
* a separate editorial CMS
* centralized Keycloak identity
* separate civic participation via Decidim
* search and workers as derived support systems

The most important architectural rule is:

> Governance authority belongs to the Governance API and must remain isolated from editorial and civic systems.
