## FILE: `docs/ai/PROJECT_CONTEXT_ARDTIRE_CIVIC_GOVERNANCE_PLATFORM_V2.md`

```md
# PROJECT CONTEXT — ARDTIRE SOCIETY CIVIC GOVERNANCE PLATFORM V2

## PRODUCT NAME

Ardtire Society Civic Governance Platform

---

## ONE-SENTENCE DESCRIPTION

A production-grade civic governance web platform that enables the Ardtire Society to manage membership, governance bodies, proposals, deliberation, voting, certification, publication, records, transparency, and institutional administration across public, member, officer, and administrative experiences.

---

## SHORT DESCRIPTION

The Ardtire Society Civic Governance Platform is the Society’s central digital operating system for self-governance. It combines a public institutional website, authenticated member portal, officer and administrative workspace, canonical governance application layer, records and publication system, and structured civic participation workflows into one coherent product.

Its purpose is to make the Society’s governance processes explicit, orderly, auditable, role-aware, procedurally legitimate, and operationally durable.

---

## LONG-FORM PRODUCT DESCRIPTION

This platform is the Society’s digital operating environment for real institutional self-governance.

It is not merely:

- a website
- a forum
- a voting widget
- a content management system
- a social platform

It is a governance platform that must combine:

- public institutional communication
- authenticated member participation
- officer and administrative operations
- proposal and decision workflows
- recordkeeping
- publication pipelines
- structured permissions
- institutional memory
- procedural legitimacy
- durable transparency

The platform must support the Ardtire Society as a real, functioning civic body with formal processes, defined roles, institutional memory, explicit lifecycle rules, and a durable public record.

Governance activity should be modeled as explicit domains and workflows rather than a loose collection of content objects. Proposals, votes, memberships, offices, records, notices, and governance actions should exist as modeled entities with defined states, transitions, permissions, and audit trails.

The canonical governance layer must be the authoritative source of truth for governance state changes and institutional records.

---

## PRODUCT PURPOSE

The platform exists to give the Society a complete digital foundation for:

- identity and standing management
- membership administration
- governance bodies and offices
- proposal drafting and advancement
- deliberation and participation
- voting and result calculation
- certification and ratification
- official publication
- recordkeeping and archives
- institutional transparency
- administrative control

It replaces fragmented governance processes, ad hoc records handling, and disconnected tools with one coherent platform for membership, proposals, voting, records, publication, and institutional administration.

---

## PRODUCT SURFACES

This is a multi-surface governance platform consisting of:

- public civic website
- authenticated member portal
- officer and administrative workspace
- canonical governance API / application layer
- publication and records management layer
- participation / deliberation integration layer
- content management layer

Each surface must remain distinct in purpose while integrated into a coherent whole.

---

## DOMAIN SUMMARY

This is a digital civic governance domain for a membership-based institution.

The platform must support:

- applications
- approvals
- membership status changes
- proposals
- deliberation
- voting
- certification
- ratification
- publication
- records management
- office-holder administration
- transparency workflows

The system must preserve:

- process integrity
- clear permissions
- traceable outcomes
- durable institutional records

In plain English, this is the Society’s digital operating environment for real self-governance.

---

## PRIMARY USERS

- public visitors
- applicants / prospective members
- members
- officers / office holders
- moderators
- clerks
- editors / publishers
- administrators
- founders / super-admin governance operators
- records administrators
- internal governance staff

---

## USER GOALS

### Public Visitors
- understand what the Society is
- understand how it is governed
- access public records, notices, and official materials
- explore published governance outputs

### Applicants
- submit application information
- track application progress
- respond to information requests
- receive approval, rejection, withdrawal handling, or next-step guidance

### Members
- sign in securely
- understand current standing and permissions
- review active governance matters
- participate in deliberation where allowed
- vote where eligible
- track outcomes and notices
- access relevant records and materials

### Officers / Office Holders
- supervise institutional workflows
- review and advance proposals
- certify outcomes
- manage governance entities
- oversee records and publication
- exercise role-bound authority in structured, auditable ways

### Administrators
- manage users, roles, standing, and configuration
- oversee workflow integrity
- review audit history
- maintain operational correctness and order

---

## PRIMARY GOALS

- provide a canonical system of record for membership, governance actions, and published outcomes
- support end-to-end governance workflows from proposal creation through voting, certification, ratification where required, publication, and archival
- enforce role-aware and standing-aware access control
- enable structured publication of notices, records, and governance outputs
- replace fragmented governance processes with explicit software-enforced workflows
- preserve legitimacy, transparency, auditability, and durable institutional memory
- make the system bootstrappable, testable, and deployable from a clean environment

---

## NON-GOALS / DEFERRED

Unless later brought into scope, initial implementation should not include:

- full judicial case management
- full land registry or title operations
- full treasury or accounting platform behavior
- ceremonial-only modules not required for operational governance
- national-scale public government functionality beyond organizational scope
- generic social networking features
- forum-first behavior that bypasses formal governance workflows
- speculative advanced constitutional simulation features not needed for initial operation

---

## CORE PRINCIPLES

The product must embody:

1. institutional legitimacy
2. explicit process
3. procedural clarity
4. clear authority boundaries
5. canonical source of truth
6. transparency with proper scope
7. traceability and accountability
8. durable institutional memory
9. separation of concerns
10. software-enforced governance discipline
11. production seriousness
12. reproducible engineering communication

---

## CORE WORKFLOWS

The platform must support these end-to-end workflows:

1. public information workflow
2. membership application workflow
3. membership status administration workflow
4. member access workflow
5. proposal authoring workflow
6. proposal advancement workflow
7. deliberation workflow
8. voting workflow
9. certification workflow
10. ratification workflow
11. publication workflow
12. recordkeeping and archival workflow
13. administrative workflow

Additional required operational workflows include:

- public browsing of constitutional and institutional information
- identity and access control across public, member, and admin surfaces
- drafting and advancing governance measures
- explicit state-machine-driven governance workflows
- voting and ballot administration for eligible members
- certification and ratification of outcomes
- publication of records, notices, registers, and governance materials
- administration of governance bodies, offices, office holders, and terms
- audit logging, historical versioning, and institutional recordkeeping
- CMS-managed public and member-facing content
- integration boundary with Decidim where appropriate

---

## KEY USER ACTIONS

- submit and track membership applications
- sign in and view current standing, permissions, notices, and active matters
- create, review, revise, sponsor, and advance proposals
- participate in deliberation and voting where eligible
- certify, ratify, publish, archive, or otherwise disposition governance outcomes where authorized
- review records, notices, statuses, and public publications
- manage roles, permissions, governance bodies, office holders, records, and publication queues

---

## FUNCTIONAL REQUIREMENTS

The system must:

1. manage identity, authentication, and role-aware access across public, member, officer, and admin areas
2. distinguish between platform identity, organizational standing, and governance role
3. support explicit workflows for applications, memberships, proposals, votes, outcomes, publications, and records
4. model governance bodies, offices, office holders, and their authority periods
5. preserve rule-version references for eligibility, quorum, threshold, certification, ratification, and effect
6. support structured deliberation while preserving separation from canonical governance state changes
7. treat votes as first-class governance events
8. support official notices, records, publications, and archives with controlled publication states
9. support CMS-managed public content and structured governance publications
10. expose a canonical internal API used by the web application and administrative interfaces
11. support conservative public read APIs where appropriate
12. support notifications for deadlines, updates, reviews, status changes, and publications
13. support audit logging and traceability for major governance and admin actions
14. support search, filtering, reporting, and export-friendly datasets where practical
15. preserve the distinction between internal drafts, authoritative internal records, pending publications, published records, and archived records

---

## CORE FUNCTIONAL DOMAINS

The platform must be designed around explicit governance domains:

1. identity and authentication
2. authorization and permissions
3. membership and standing
4. governance bodies
5. offices and office holders
6. proposals / measures / motions / resolutions
7. deliberation / civic participation
8. voting
9. certification / ratification / outcome recording
10. records / registers / archives
11. notices / publications
12. content management
13. notifications
14. administration and oversight

---

## BUSINESS RULES

- only authenticated and authorized users may perform governance actions beyond public read-only access
- governance outcomes must preserve the exact rule and version context used for eligibility, quorum, threshold, certification, ratification, and effect
- governance entities must follow explicit state machines; invalid transitions are not permitted
- public publication must occur only after required internal review, certification, and ratification conditions are satisfied where applicable
- membership and standing changes must be governed, explicit, and auditable
- permissions must reflect both role and standing, not role alone
- canonical governance state changes must occur through formal domain operations, not via discussion threads or content edits
- visibility rules must apply consistently across objects, actions, records, attachments, publications, and workflow stages

---

## ROLES AND ACCESS SUMMARY

### Public Visitor / Observer
Can view public content, notices, constitutional materials, public records, and published governance outputs.

### Applicant
Can apply, provide information, and track limited personal application state.

### Member
Can access member-only areas, participate in eligible governance workflows, review permitted records, and receive relevant notices.

### Officer / Office Holder
Can review and advance proposals, certify outcomes, manage governance processes, and exercise authority associated with office subject to rules and scope.

### Moderator / Clerk / Editor / Operational Staff
Can manage content operations, moderation, workflow support, records preparation, publication review, and related duties according to role.

### Administrator / Founder / Superuser
Can manage configuration, governance structures, role assignment, visibility rules, system settings, and exceptional administrative workflows. These actions must be tightly permissioned and especially auditable.

---

## VISIBILITY MODEL

The system must enforce multiple visibility levels, including:

- public
- authenticated-only
- member-only
- role-restricted
- officer-only
- admin-only
- draft / internal
- pending publication
- archived

These rules must apply consistently across:

- proposals
- applications
- records
- publications
- votes
- outcomes
- attachments
- workflow stages
- review queues
- actions

---

## STATE MACHINES AND RULE MODELING

Governance lifecycles should be modeled as explicit state machines with:

- defined states
- allowed transitions
- guards and validation rules
- side effects
- terminal states
- audit events
- rule-version references where applicable

This is especially important for:

- membership application lifecycle
- membership status lifecycle
- proposal lifecycle
- voting lifecycle
- certification lifecycle
- ratification lifecycle
- publication lifecycle
- archival lifecycle

The system must be able to represent and enforce or persist procedural concepts such as:

- who can create which proposal types
- who can sponsor or review a proposal
- what conditions must be met before voting
- who is eligible to vote
- quorum requirements
- threshold calculations
- certification requirements
- ratification requirements
- who may publish official records
- who may suspend or restore a member
- who may assign or remove roles
- timing and deadline rules
- effective dates
- supersession rules
- archival rules

Where feasible, rule context should be versioned and attached to outcomes so the system can later explain not only what happened, but under which governing procedural regime it happened.

---

## DATA INTEGRITY, AUDITABILITY, AND RECORDS

For major governance and administrative events, the platform should preserve:

- actor
- timestamp
- action type
- affected entity
- prior state
- next state
- authority or role context
- notes or rationale where appropriate
- rule context where applicable
- publication status where relevant

The platform must clearly distinguish between:

- internal drafts
- internal authoritative records
- pending publications
- published official records
- archived records

Official publications must be structured, searchable, discoverable, and suitable for long-term reference.

---

## PUBLIC EXPERIENCE EXPECTATIONS

The public-facing side must communicate seriousness, legitimacy, transparency, and civic order.

It must not feel like a generic startup landing page or lightweight forum.

Public users should be able to discover:

- what the Society is
- what its institutional character is
- how it is governed
- what official materials and records exist
- what notices and publications are active
- what decisions or proposals have been published
- how transparency and accountability are handled

---

## MEMBER EXPERIENCE EXPECTATIONS

The authenticated member experience should function as a real civic operating portal.

Members should be able to quickly understand:

- current standing
- permissions and available actions
- active governance matters
- notices and deadlines
- voting opportunities
- discussion or participation spaces
- accessible records
- profile and organizational information relevant to participation

---

## OFFICER AND ADMIN EXPERIENCE EXPECTATIONS

Administrative and officer-facing workflows should prioritize:

- correctness
- clarity
- auditability
- operational safety
- procedural confidence
- manageable workflow supervision

Authorized users should be able to:

- review membership cases
- manage governance structures
- assign roles and office holders
- supervise proposal workflows
- certify or publish records where authorized
- manage structured content
- monitor institutional activity
- review audit trails
- maintain operational integrity

---

## CONTENT MANAGEMENT REQUIREMENTS

The platform must support:

- CMS-managed public pages
- notices
- news
- governance information
- structured publications
- constitutional and institutional materials
- public content editable without code changes
- editorial workflow with draft, review, approval, and publish states

The content layer supports presentation but is not the source of truth for canonical governance state changes.

---

## SEARCH, FILTERING, REPORTING

The platform should support:

- search and filtering across members, applications, proposals, records, office holders, and publications
- filtering by status, date, governance body, visibility, actor, decision type, office, and standing
- operational reporting views
- governance reporting views
- export-friendly datasets where practical
- searchable and discoverable institutional records and archives

---

## NOTIFICATIONS

Defaults:

- email: yes
- SMS: no by default
- push notifications: no by default
- internal notifications: yes

Users should be informed of:

- governance events
- deadlines
- application updates
- status changes
- publications
- review requests
- tasks where relevant

---

## SECURITY AND DATA SENSITIVITY

- PII: yes
- financial data: minimal at most in v1; not a full finance platform
- health data: no
- internal-only admin features: yes
- audit logging: yes
- compliance concerns: privacy, retention, records integrity, secure access control

Security requirements include:

- authenticated admin actions
- role-based and standing-aware permissions
- validated external input
- protected sensitive routes
- secure session and token handling
- secrets stored only in environment or secure config
- audit logging where needed

---

## REQUIRED INTEGRATIONS

The platform must account for:

- Keycloak for authentication / SSO
- PostgreSQL (Supabase) as primary data store
- Prisma as canonical schema / ORM workflow
- Payload CMS for content management
- Decidim for civic participation integration
- OpenAPI-generated governance API contract
- typed client package consumed by frontend and internal consumers
- email / notification infrastructure
- file / media storage for records and publication assets
- local, staging, and production environments
- transactional email provider
- S3-compatible object storage
- analytics and observability services
- webhook-driven integrations where useful

External systems may support identity, content, participation, storage, or notifications, but the core governance state and institutional workflow logic must remain authoritative inside the primary platform.

---

## API EXPECTATIONS

- public API: limited and conservative, mostly read-oriented
- internal API: canonical and required
- third-party API integration: yes
- webhook support: yes where useful
- style: REST
- contract: OpenAPI required

The API contract must be:

- current
- generated
- enforced
- consumed by typed clients

Governance-critical endpoints must have:

- explicit schemas
- input validation
- predictable error contracts

---

## DEPLOYMENT CONTEXT

- target environment: cloud-first, containerized
- environments: local, test, staging, production
- tenancy model: single-tenant
- geographic constraints: US-hosted infrastructure is an acceptable default

Separate deployments are expected for:

- web application
- governance API
- Keycloak
- Payload CMS
- PostgreSQL
- Decidim

Preferred deployment characteristics:

- environment isolation
- HTTPS
- secrets management
- backups
- CI/CD readiness

---

## EXISTING STARTING POINT

- existing repo or planning direction: yes
- existing code or scaffolding: partial
- existing schema direction: yes
- existing docs or architecture notes: yes
- existing design direction: yes, still evolving

Do not assume any specific existing files are present unless explicitly provided or verified.

---

## KNOWN CONSTRAINTS

- governance rules may evolve during implementation
- the platform must balance transparency with internal confidentiality
- initial implementation should avoid unnecessary distributed complexity
- canonical governance state, content, deliberation, and admin tooling must remain conceptually separated
- governance lifecycles must be modeled as explicit auditable state machines
- outcomes must persist the exact rule versions used
- no dev-only mock auth in production; real Keycloak auth is required
- the governance API is the canonical mutation layer
- CMS content must be editable without hardcoding editorial content in the frontend
- the system must be production-ready in architecture and implementation direction, not just scaffolded
- the monorepo must avoid Bazel
- strong type safety, deterministic contracts, and separation of concerns are required
- the platform must be suitable for long-term governance and records durability

---

## KNOWN RISKS

- evolving governance rules may cause rework unless state machines and rule versioning are modeled cleanly
- authorization mistakes could expose sensitive data or actions
- cross-system integration complexity may increase delivery risk if boundaries are not kept tight
- overly generic CRUD modeling could undermine procedural correctness and institutional credibility
- large multi-response output may become incoherent unless continuity and handoff discipline are maintained

---

## NON-FUNCTIONAL REQUIREMENTS

The system must prioritize:

- performance
- scalability
- reliability
- security
- accessibility
- maintainability
- auditability
- observability
- modularity
- extensibility
- operational readiness
- developer experience
- reproducibility

Detailed expectations:

- fast public pages
- responsive dashboards
- efficient filtered queries
- indexed and paginated access patterns
- transactional integrity for critical state changes
- durable record persistence
- WCAG 2.1 AA target for public and member-facing surfaces
- strict typing
- clean module boundaries
- health checks, metrics, structured logging, and error tracking
- newcomer-friendly setup and workspace consistency

Required quality level:

- production-grade
- enterprise-grade
- government-grade in seriousness and discipline
- secure by default
- strongly typed end to end
- auditable for governance-critical actions
- test-covered across critical workflows
- API-contract driven
- deployment-ready in architecture and artifact design
- maintainable by a small but serious engineering team

---

## PREFERRED IMPLEMENTATION STYLE

- modular monolith first
- strong domain boundaries
- production-minded TypeScript
- deterministic setup
- tests for core workflows from the start
- the simplest architecture that can credibly support the requirements
- explicit assumptions rather than stalling on minor ambiguity

---

## IMPLEMENTATION CONSTRAINTS

### Preferred Stack
- Frontend: TanStack Start using SolidJS and TypeScript; explicitly not React
- Backend: Hono-based TypeScript governance API
- Database: PostgreSQL (Supabase)
- ORM / schema tooling: Prisma as canonical
- Authentication / SSO: Keycloak
- Authorization model: RBAC with domain-aware policy checks
- CMS: Payload CMS
- Background jobs: application-owned worker/jobs, lightweight by default
- Caching: minimal initially; prefer query optimization and HTTP caching first
- Object storage: S3-compatible
- Search: PostgreSQL full-text search initially
- Real-time layer: none initially
- API style: REST
- Contract / source of truth: OpenAPI
- Testing: unit + integration + e2e + contract
- Package manager: pnpm
- Repository style: polyglot monorepo without Bazel
- Deployment target: Dockerized cloud deployment
- CI/CD: GitHub Actions
- Observability: structured logs + metrics + health checks + error tracking
- Infrastructure as code: Terraform preferred

### Version Constraints
- Node: 20.x LTS
- pnpm: 9.x
- TypeScript: 5.x
- database: PostgreSQL 16.x preferred
- use current stable compatible versions of the chosen frameworks and libraries unless a stricter version pin is specified later

### Repository Structure
#### Apps
- apps/web
- apps/gov-api
- apps/cms
- apps/worker
- apps/auth-config

#### Packages
- packages/config
- packages/types
- packages/validation
- packages/domain
- packages/db
- packages/auth
- packages/gov-client
- packages/ui
- packages/testing

### Repository Preferences
- no Bazel unless explicitly approved
- pnpm workspaces
- TypeScript strict mode
- shared tsconfig strategy
- shared environment validation strategy
- lint and format tooling required

### Code Quality Rules
- prefer strict typing
- avoid any unless unavoidable
- prefer schema validation at boundaries
- prefer explicit interfaces and contracts
- keep module boundaries clear
- favor maintainability over cleverness

### Architecture Constraints
- modular monolith
- single primary relational database
- SSR allowed and preferred where beneficial
- edge runtime not required
- background workers allowed
- cron jobs allowed where justified

### Testing Requirements
- unit tests for domain logic and utility layers
- integration tests for API routes, auth boundaries, and persistence workflows
- contract tests for OpenAPI conformance
- e2e tests for critical user and governance workflows
- migration and seed validation from zero-state setup
- production boot verification for critical services where feasible
- test fixtures and seeds where needed

### Documentation Requirements
The implementation must include:
- README
- environment variable reference
- architecture summary
- setup instructions
- run instructions
- migration instructions
- testing instructions
- deployment notes

---

## DEFINITION OF IMPLEMENTATION COMPLETENESS

The system is not “done” merely because it has been described.

Treat a subsystem as substantially implemented only when the relevant combination of the following exists, as appropriate:

- requirements are clear enough
- architecture is specified
- repository and file structure are defined
- source code is generated
- schemas and contracts are defined
- auth and permission behavior are defined
- tests are generated or specified precisely
- configuration is defined
- run instructions are clear
- major risks and gaps are called out
- the output is understandable enough for another engineer to continue without hidden context

Also distinguish between:

- generated completeness
- reviewed completeness
- verified completeness

Do not imply verified completeness unless it has actually occurred.