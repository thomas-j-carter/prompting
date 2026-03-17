# PROJECT_CONTEXT

## 1. Document Purpose

This document defines the authoritative first-pass project context for the **Ardtire Society Civic Governance Platform**. It is intended to serve as a foundational source-of-truth artifact for planning, architecture, implementation, testing, and delivery.

This document answers the question:

**What is this system, who is it for, what must it do, what constraints govern it, and what quality bar must it meet?**

It should be read before:
- architecture design
- data modeling
- API design
- route planning
- authorization design
- workflow/state-machine modeling
- implementation sequencing
- testing strategy
- deployment planning

This document is intentionally product-and-engineering oriented. It is not a marketing description. It exists to align human contributors and AI implementation systems on the same practical reality.

---

## 2. Product Identity

### 2.1 Product Name
**Ardtire Society Civic Governance Platform**

### 2.2 Product Category
A production-grade civic governance, membership administration, institutional records, and participation platform.

### 2.3 Product Summary
The Ardtire Society Civic Governance Platform is the canonical digital platform through which Ardtire Society manages:
- public institutional information,
- membership lifecycle administration,
- governance participation,
- proposal and voting workflows,
- ratification and certification processes,
- publication and gazette workflows,
- office-holder and governance body administration,
- institutional records and auditability,
- and selected civic participation integrations.

It is not merely a public website. It is a full operational governance system with public, member, administrative, and institutional recordkeeping responsibilities.

---

## 3. Product Purpose

The purpose of this platform is to provide a durable, production-ready digital operating system for the governance life of Ardtire Society.

More specifically, the platform must enable Ardtire Society to:

1. present public-facing institutional information clearly and credibly,
2. manage applicants and members through structured workflows,
3. create and administer governance proposals and measures,
4. run formal participation and voting processes,
5. certify and ratify outcomes under explicit rules,
6. publish enacted decisions and official notices,
7. maintain durable institutional records,
8. administer governance bodies, offices, and office holders,
9. preserve auditability, traceability, and rule-version integrity,
10. support long-term evolution into a broader and more mature civic-digital governance system.

This platform should be treated as the **canonical operational system** for the governance domains in scope.

---

## 4. Primary Objectives

The primary objectives of the system are:

### 4.1 Governance Execution
Enable structured, explicit, traceable governance operations rather than informal or ad hoc decision handling.

### 4.2 Membership Administration
Provide reliable workflows for application, review, approval, rejection, suspension, restoration, and status tracking of members.

### 4.3 Participation Infrastructure
Allow eligible participants to review proposals, understand context, vote where authorized, and see outcomes that are procedurally grounded.

### 4.4 Institutional Transparency
Publish appropriate public information, outcomes, registers, notices, and official records in a consistent and trustworthy format.

### 4.5 Durable Recordkeeping
Preserve decisions, rule references, versions, certifications, timestamps, and action histories so that governance actions remain understandable and defensible over time.

### 4.6 Operational Correctness
Model governance procedures as explicit workflows and state machines with enforceable transitions, not as loosely connected CRUD forms.

### 4.7 Production Readiness
Deliver an actual deployable system with real authentication, real persistence, real validation, real tests, and real operational readiness.

---

## 5. Primary Users

The platform serves multiple user classes with different levels of visibility, permission, and responsibility.

### 5.1 Public Visitors
Users who are not authenticated and are accessing public institutional information.

Typical needs:
- read public constitutional or institutional materials,
- review public notices, publications, or gazette entries,
- understand Ardtire Society’s governance structure,
- access public-facing transparency information,
- browse public content and official updates.

### 5.2 Applicants / Prospective Members
Users who may apply for membership or interact with pre-membership workflows.

Typical needs:
- review membership information,
- submit an application,
- track high-level application status,
- receive communications or next-step requests.

### 5.3 Members
Authenticated users who belong to the Society and may have voting, participation, or member-only access rights.

Typical needs:
- access member-only information,
- review proposals and governance materials,
- vote on eligible measures,
- view participation history,
- manage profile and standing-related details,
- access notices relevant to membership.

### 5.4 Officers
Users who hold formal institutional roles with governance or operational authority.

Typical needs:
- manage or review governance workflows,
- perform approvals or certifications where authorized,
- access office-specific tools and records,
- oversee administrative processes.

### 5.5 Moderators / Reviewers
Users responsible for reviewing content, submissions, or workflow stages.

Typical needs:
- review applications or proposals,
- enforce moderation or procedural quality,
- move items through limited workflow stages,
- flag issues for further action.

### 5.6 Editors / Publishers
Users responsible for publication and content management.

Typical needs:
- manage CMS content,
- prepare official publication records,
- publish notices, gazette entries, or public pages,
- ensure presentation quality and consistency.

### 5.7 Administrators
Users responsible for system administration, configuration, oversight, and operational control.

Typical needs:
- manage users and roles,
- oversee governance entities and records,
- operate internal administrative surfaces,
- review audit data,
- maintain high-level institutional continuity.

### 5.8 Founders / Super Administrators
Highest-privilege operators responsible for environment control, foundational setup, and exceptional administrative actions.

Typical needs:
- full platform oversight,
- emergency and bootstrap operations,
- system-wide governance configuration,
- critical institutional continuity tasks.

### 5.9 Internal Governance Staff / Records Administrators
Users focused on records, compliance with process, and institutional durability.

Typical needs:
- manage archival records,
- verify publication completeness,
- inspect procedural history,
- preserve canonical institutional data.

---

## 6. Core Product Domains In Scope

The first major version of the platform should support the following domains.

### 6.1 Identity and Access
- authentication,
- session handling,
- user-to-role mapping,
- user-to-member relationship handling,
- authorization boundary enforcement,
- member/admin/public surface separation.

### 6.2 Membership
- application intake,
- review workflows,
- approvals and rejections,
- suspension and reinstatement handling,
- membership statuses and classes,
- membership-related audit events.

### 6.3 Governance Bodies and Offices
- governance bodies,
- offices,
- office holders,
- appointments,
- terms of office,
- role-based operational authority.

### 6.4 Proposal and Measure Management
- motions,
- proposals,
- resolutions,
- amendments,
- constitutional measures,
- lifecycle states,
- supporting documents,
- publication readiness.

### 6.5 Voting and Participation
- ballot creation or coordination,
- eligibility checks,
- member participation,
- vote capture,
- procedural validation,
- result calculation,
- certification handoff.

### 6.6 Certification and Ratification
- rule-aware outcome evaluation,
- quorum handling,
- threshold checks,
- certification records,
- ratification decisions,
- rejection/failure handling,
- durable outcome persistence.

### 6.7 Publication and Gazette
- official publication flows,
- enacted outcomes,
- notices,
- registers,
- governance announcements,
- public records presentation.

### 6.8 Records and Audit
- immutable or durable event history where appropriate,
- actor tracking,
- timestamped lifecycle transitions,
- version references,
- action provenance,
- institutional historical traceability.

### 6.9 Content Management
- public pages,
- structured institutional content,
- editorial workflows,
- content ownership separation from application logic.

---

## 7. Core Workflows

The platform must support the following major end-to-end workflows.

### 7.1 Public Information Workflow
A public visitor can access the platform and browse public institutional materials, public notices, official publications, governance explanations, and transparency-related content without authentication.

### 7.2 Membership Application Workflow
A prospective member can review membership information, submit an application, and enter a structured review pipeline where internal users can assess, approve, reject, or request follow-up.

### 7.3 Member Access Workflow
An authenticated member can sign in via real identity infrastructure, access the member area, and interact with content and workflows based on their actual permissions and standing.

### 7.4 Proposal Lifecycle Workflow
Authorized users can draft governance proposals or measures which then move through explicit lifecycle states such as:
- draft,
- internal review,
- ready for publication,
- published,
- open for participation or vote,
- closed,
- certified,
- ratified or rejected,
- archived.

Exact state names may evolve, but the lifecycle must remain explicit and enforceable.

### 7.5 Deliberation and Review Workflow
Appropriate actors can review proposals, validate completeness, check readiness conditions, and advance or return items according to role and policy.

### 7.6 Voting Workflow
Eligible members can participate in ballots or other formal voting workflows. The system must enforce eligibility rules, timing rules, and procedural integrity requirements.

### 7.7 Certification Workflow
After participation closes, authorized users or system processes evaluate results against the governing rule set, including quorum, thresholds, and eligibility references.

### 7.8 Ratification Workflow
Where ratification is required, the system records ratification or failure, stores rule-version context, and transitions the matter into its terminal or next institutional state.

### 7.9 Publication Workflow
Once a matter reaches publication readiness, editors/publishers can publish public-facing outcomes, notices, gazette entries, and supporting records.

### 7.10 Office and Governance Administration Workflow
Administrators can manage governance bodies, offices, office holders, appointments, and term-related information.

### 7.11 Audit and Records Workflow
Authorized internal users can inspect histories, actions, transitions, and records to understand what happened, when, why, and under what rule context.

---

## 8. Non-Goals / Deferred Scope

The following areas should be treated as out of scope for the initial implementation unless explicitly brought back in:

### 8.1 Judicial Domain
A full judicial or dispute-resolution system is deferred.

### 8.2 Land Registry Domain
A full land-registry or cadastre system is deferred.

### 8.3 Broad Social Networking Features
The platform is not intended to become a generic community social network.

### 8.4 General-Purpose Forum Platform
Light discussion or deliberation support may exist, but the system is not primarily a general-purpose forum product.

### 8.5 Informal Messaging Platform
This is not a Slack/Discord replacement.

### 8.6 Multi-Tenant SaaS Generalization
The initial system is for Ardtire Society, not a generalized white-label governance SaaS.

### 8.7 Unbounded Workflow Customization
Initial workflows should be explicit and well-modeled, not infinitely user-configurable.

---

## 9. Product Constraints

The following constraints are mandatory and should shape all implementation decisions.

### 9.1 Canonical Mutation Boundary
The governance API must be the canonical mutation layer for governance-domain operations.

Frontend clients, admin surfaces, and integrations should not directly bypass core domain logic for critical mutations.

### 9.2 Explicit Governance State Machines
Governance lifecycles must be modeled as explicit state machines with:
- allowed transitions,
- guards,
- side effects,
- terminal states,
- and auditability.

### 9.3 Rule-Version Persistence
Outcomes that depend on procedural rules must persist the exact rule version(s) used for:
- eligibility,
- quorum,
- thresholds,
- certification,
- ratification,
- and other outcome-affecting governance calculations.

### 9.4 Real Authentication
Production must use real Keycloak-based authentication and authorization.
No mock auth, dev stubs, or placeholder production auth behavior is acceptable.

### 9.5 CMS-Managed Content
Editorial/public content should be managed through the CMS rather than hardcoded into the application wherever practical.

### 9.6 Strong Type Safety
The system should aim for strong typing across:
- API schemas,
- domain models,
- DTOs,
- clients,
- validation boundaries,
- and persistence interactions.

### 9.7 Monorepo Constraint
The project should use a polyglot monorepo and should not assume Bazel.

### 9.8 Production, Not Prototype
The target is not a demo-only scaffold. The system must be implementable and operable in a production setting.

### 9.9 Auditability and Durability
Governance-critical actions must be inspectable after the fact. Historical understanding is a product requirement, not an optional extra.

### 9.10 Clean Separation of Concerns
Public content delivery, governance operations, admin workflows, participation logic, and records management must be separated cleanly enough that the system remains maintainable over time.

---

## 10. Required Integrations

The system must account for the following integration boundaries.

### 10.1 Keycloak
Used for:
- authentication,
- SSO,
- identity provider integration,
- role/claims support,
- secure session/user identity foundation.

### 10.2 PostgreSQL
The primary system of record for governance application data.

### 10.3 Prisma
The canonical schema and ORM workflow for application modeling and persistence.

### 10.4 Payload CMS
Used for:
- structured content management,
- editorial workflows,
- public/member content operations,
- content administration.

### 10.5 Decidim
Used as a civic participation integration boundary where appropriate.
The exact integration shape may vary, but the platform architecture must recognize Decidim as a real system boundary.

### 10.6 OpenAPI
The governance API must expose and maintain a formal OpenAPI contract.

### 10.7 Typed Client Consumption
A typed client package should consume the governance API contract for safe frontend/server integration.

### 10.8 Email / Notifications
The system should support workflow-triggered notifications such as:
- application updates,
- publication notices,
- member workflow messages,
- process milestones.

### 10.9 Media / File Storage
Needed for:
- records attachments,
- publication artifacts,
- uploaded documents,
- media assets,
- supporting institutional files.

---

## 11. Required Quality Level

The system must meet a high standard appropriate for institutional governance software.

### 11.1 Production-Grade
The implementation must be capable of real deployment and sustained operation.

### 11.2 Secure by Default
Security must be built into the design:
- auth boundaries,
- authorization enforcement,
- validation,
- secrets handling,
- secure defaults,
- operational hardening.

### 11.3 Correctness-Oriented
Governance outcomes must reflect correct workflow behavior and rule application, not merely successful CRUD operations.

### 11.4 Auditable
Critical actions, lifecycle transitions, and outcome derivations must be inspectable later.

### 11.5 Contract-Driven
The API must be schema-defined, consistent, and consumable through typed clients.

### 11.6 Test-Covered
Critical workflows must be protected by meaningful automated tests.

### 11.7 Maintainable
The architecture should be understandable and sustainable for continued development.

### 11.8 Deployment-Ready
The system should be designed so that web, API, auth, CMS, database, and related infrastructure can be deployed and operated with confidence.

### 11.9 Institutionally Durable
Design choices should favor long-term traceability, clarity, and continuity over short-term convenience.

---

## 12. Implementation Constraints

### 12.1 Frontend
**TanStack Start with SolidJS**

The primary web application should serve:
- public experience,
- member experience,
- administrative experience,
- and supporting server/client application flows.

### 12.2 Backend
**Hono-based TypeScript governance API**

This API is the canonical application API for governance-domain mutations and should encapsulate business logic, domain workflows, validation boundaries, and integration orchestration.

### 12.3 Database
**PostgreSQL**

### 12.4 Auth
**Keycloak**

### 12.5 Hosting
A cloud-capable multi-service deployment topology supporting separate deployable concerns for:
- web application,
- governance API,
- CMS,
- Keycloak,
- PostgreSQL,
- Decidim,
- storage,
- and supporting operational services.

Exact provider choice can remain flexible, but the platform must be designed for real production hosting.

### 12.6 Package Manager
**pnpm**

### 12.7 Repository Style
**Polyglot monorepo without Bazel**

### 12.8 Testing Requirements
The system must include:
- unit tests,
- integration tests,
- contract tests,
- end-to-end tests for critical workflows,
- migration validation,
- seed validation,
- and production boot sanity verification.

### 12.9 API Contract Requirements
The governance API must:
- define explicit schemas,
- generate and maintain OpenAPI,
- keep implementation aligned with contract,
- support typed client generation/consumption,
- and expose predictable validation and error behavior.

---

## 13. Architectural Principles

The following principles should govern system design.

### 13.1 Canonical Domain Logic Lives Behind the API
Critical mutation logic should not be duplicated across clients.

### 13.2 Workflow Clarity Over Cleverness
Governance procedures must be understandable and inspectable.

### 13.3 Institutional Records Matter
Historical traceability is a first-class concern.

### 13.4 Explicit Over Implicit
Permissions, transitions, states, and outcome rules should be explicit.

### 13.5 Content and Application Logic Should Be Separated
CMS-managed content should not be entangled with core domain workflow code.

### 13.6 Schema Discipline Matters
Types, contracts, and persistence models should remain synchronized and intentional.

### 13.7 Strong Defaults, Extensible Future
The initial version should be disciplined and bounded, but not dead-end future institutional growth.

---

## 14. Expected Surfaces

The platform will likely include at least the following surfaces.

### 14.1 Public Surface
For public-facing institutional information, publications, notices, and general content.

### 14.2 Member Surface
For authenticated member access, participation, voting visibility, and member-specific content/tools.

### 14.3 Admin Surface
For operational control, governance administration, review workflows, records handling, and system oversight.

### 14.4 CMS Surface
For editorial and content operations.

### 14.5 Governance API Surface
For canonical domain operations and system integration.

### 14.6 External Integration Surfaces
For auth, Decidim, notifications, storage, and related supporting infrastructure.

---

## 15. Success Criteria

This project should be considered successful when the platform can do the following reliably:

1. authenticate real users through Keycloak,
2. distinguish public, member, and admin capabilities correctly,
3. manage membership lifecycle workflows end to end,
4. create and advance governance proposals through explicit lifecycle stages,
5. support formal participation and voting processes,
6. calculate and persist outcomes with rule-version traceability,
7. certify and ratify outcomes where applicable,
8. publish official outputs and public records,
9. maintain auditable histories of critical actions,
10. run in production architecture with real persistence, validation, and test coverage.

---

## 16. Risks This Context Implies

The project context implies several important engineering and product risks that should be handled explicitly during design and implementation.

### 16.1 Workflow Complexity Risk
Governance systems become fragile when lifecycle logic is spread across UI code, ad hoc conditions, and database flags.

**Implication:** state machines and transition services are required.

### 16.2 Authorization Complexity Risk
Multiple actor classes with different scopes can produce inconsistent permissions if not modeled centrally.

**Implication:** a formal permission matrix and role-policy layer are required.

### 16.3 Historical Integrity Risk
If the system stores only final results without rule references and procedural context, governance outcomes may become difficult to interpret later.

**Implication:** durable audit and rule-version references are required.

### 16.4 CMS / Application Coupling Risk
If editorial content is hardcoded into app code, content operations will become brittle.

**Implication:** content ownership boundaries must be explicit.

### 16.5 Integration Boundary Risk
Keycloak, Payload, Decidim, storage, and notifications can create operational fragility if their boundaries are vague.

**Implication:** integration contracts and failure handling must be planned early.

### 16.6 Prototype Drift Risk
Governance software can remain permanently half-scaffolded if implementation accepts shortcuts in auth, workflow, or testing.

**Implication:** production-readiness must remain a hard requirement throughout implementation.

---

## 17. Canonical Summary

The Ardtire Society Civic Governance Platform is a production-grade institutional governance platform for Ardtire Society.

It is designed to:
- manage membership,
- administer governance,
- execute proposal and voting lifecycles,
- certify and ratify outcomes,
- publish official records,
- preserve institutional history,
- and provide durable, auditable civic-digital operations.

It must be built as a real system, not a mockup:
- TanStack Start + SolidJS frontend,
- Hono + TypeScript governance API,
- PostgreSQL database,
- Prisma schema workflow,
- Keycloak authentication,
- Payload CMS content management,
- Decidim integration boundary,
- OpenAPI contract discipline,
- monorepo without Bazel,
- and strong test coverage for critical workflows.

The system’s defining qualities are:
- explicit governance workflows,
- real production architecture,
- auditability,
- rule-version traceability,
- strong separation of concerns,
- and institutional durability.

---

## 18. Status of This Document

**Status:** First-pass canonical project context  
**Intended use:** Source-of-truth input for architecture, implementation planning, and follow-on specification documents  
**Next likely companion documents:**
- `docs/ai/ARCHITECTURE_SUMMARY.md`
- `docs/ai/REPO_BLUEPRINT.md`
- `docs/ai/FILE_IMPLEMENTATION_ORDER.md`
- `docs/ai/AI_RULES.md`
- `docs/product/membership.md`
- `docs/governance/constitutional-model.md`
- `docs/governance/proposal-lifecycle.md`
- `docs/product/route-map.md`