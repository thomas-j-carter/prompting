## FILE: `docs/deployment/deployment-overview.md`

# Deployment Overview

This document describes the intended deployment model for the Ardtire Society Civic Governance Platform.

Its purpose is to define:

- environment strategy
- deployable units
- operational dependencies
- deployment ordering
- secrets and configuration expectations
- observability expectations
- backup and recovery direction
- release and rollback considerations

Unless explicitly verified in the current environment, this document should be treated as the intended deployment architecture and operating guide rather than proof that all deployment automation already exists.

---

## 1. Deployment Goals

The deployment model must support a platform that is:

- production-minded
- auditable
- maintainable
- secure by default
- environment-isolated
- reproducible
- suitable for long-term institutional use

The deployment strategy should be intentionally boring where possible.

That means favoring:

- clear service boundaries
- explicit config
- containers
- secrets management
- repeatable deployment steps
- clear health checks
- rollback-aware release behavior

---

## 2. Environment Model

The platform should support at least the following environments:

### Local
For developer setup, experimentation, and implementation work.

### Test
For automated validation, CI-backed checks, and isolated pre-integration verification.

### Staging
For realistic pre-production verification, smoke testing, contract checks, and stakeholder review.

### Production
For the live institutional platform.

Each environment should have clear separation in:

- URLs
- secrets
- databases
- storage buckets or namespaces
- email providers or modes
- observability labels
- auth configuration
- deployment pipelines where appropriate

---

## 3. Major Deployable Units

The architecture expects separate operational units for the following major surfaces.

### 3.1 Web Application

Responsibilities:

- public website
- member portal
- officer/admin UI surface
- SSR or hybrid rendering behavior as implemented
- frontend auth integration
- public and authenticated UI delivery

### 3.2 Governance API

Responsibilities:

- canonical governance mutations
- validation
- lifecycle enforcement
- permission-aware reads
- health/readiness endpoints
- OpenAPI-aligned API behavior

### 3.3 Worker

Responsibilities:

- background jobs
- asynchronous notification dispatch
- scheduled processing
- retryable background work
- long-running or deferred operational tasks

### 3.4 CMS

Responsibilities:

- editorial content management
- public page content
- notices/news/editorial materials
- publication and preview behavior where applicable

### 3.5 Keycloak

Responsibilities:

- authentication
- identity provider integration
- realm/client configuration
- login/session token issuance

### 3.6 PostgreSQL

Responsibilities:

- canonical relational persistence
- governance state
- records
- audit context
- workflow state
- application persistence

### 3.7 Optional Supporting Services

May include:

- object storage
- email provider integration
- Decidim deployment
- log/metrics aggregation
- error tracking services
- cache layer if later justified

---

## 4. Recommended Deployment Style

A strong initial deployment style is:

- containerized services
- environment-specific configuration
- HTTPS everywhere
- secret injection through the deployment platform
- managed PostgreSQL where practical
- managed object storage where practical
- GitHub Actions or equivalent for CI/CD
- health and readiness checks for all core services

Infrastructure may be provisioned with Terraform or equivalent infrastructure-as-code tooling when the implementation reaches that stage.

---

## 5. Deployment Topology

A production-minded topology should logically separate concerns even if hosted under a shared cloud account.

A practical default topology may look like:

- `web` service
- `gov-api` service
- `worker` service
- `cms` service
- `keycloak` service
- `postgres` database
- object-storage bucket(s)
- email provider integration
- observability stack integration

### Example Public Surface Mapping

- public site under the public web domain
- member/admin UI under the same primary web surface with route/visibility separation, or under separate subdomains if later justified
- API under a dedicated API host
- CMS under an internal or controlled editorial host
- Keycloak under a dedicated auth host

The exact domain/subdomain map should be documented once finalized.

---

## 6. Environment Separation Rules

Every environment should separate at least the following:

- database instances or schemas
- auth realm/client configuration as appropriate
- storage buckets or prefixes
- secrets
- email mode and recipients
- observability labels
- deployment URLs

Never reuse production secrets in non-production environments.

Never point staging or test services at production data stores unless a clearly documented exception exists and is strongly controlled.

---

## 7. Deployment Order

A dependency-aware deployment order typically looks like:

1. foundational infrastructure
2. PostgreSQL
3. object storage and email integration config
4. Keycloak
5. CMS
6. governance API
7. worker
8. web application
9. smoke tests
10. post-deploy verification

This order reduces avoidable startup and dependency failures.

---

## 8. Secrets and Configuration

The deployment model should use secure secret injection through the deployment platform or secret-management system.

Secrets and sensitive config commonly include:

- database connection strings
- Keycloak client secrets
- session/auth secrets
- CMS secrets
- object-storage credentials
- email provider credentials
- observability DSNs or tokens
- third-party integration credentials

Non-secret environment variables may still be important and should be documented clearly.

See `docs/reference/environment-variables.md`.

### Rule

Do not store real secrets in source control.

---

## 9. Database Deployment and Migration Strategy

The deployment model must define how schema changes are applied.

Recommended principles:

- migrations are version-controlled
- migrations are reviewed
- migrations are applied intentionally during deployment
- rollback implications are understood before release
- seed behavior is environment-aware
- destructive operations are explicit, not accidental

### Release Rule

Do not treat migrations as an afterthought. Governance and record systems are especially sensitive to data integrity failures.

### Minimum Migration Documentation

The deployment process should eventually document:

- when migrations run
- who or what runs them
- how failures are detected
- how rollback is handled
- how seed data differs by environment

---

## 10. Keycloak Deployment Considerations

Because Keycloak is a first-class dependency, deployment planning should explicitly cover:

- realm import/export strategy
- client configuration
- redirect URI management
- hostname and issuer consistency
- secret handling
- admin access handling
- upgrade strategy

Do not leave auth deployment as an untracked manual side-problem if production behavior depends on it.

---

## 11. CMS Deployment Considerations

Payload deployment should define:

- database/storage dependencies
- admin access control
- preview behavior
- media storage behavior
- editorial workflow support
- public-facing integration boundary with the web app

The CMS deployment must not accidentally become the mutation layer for canonical governance state.

---

## 12. Worker Deployment Considerations

If a worker exists, deployment should define:

- job sources
- retry behavior
- idempotency expectations
- concurrency assumptions
- queue or schedule model
- logging behavior
- failure visibility

Background processing should be treated as operational infrastructure, not an invisible afterthought.

---

## 13. Observability Requirements

A deployable institutional platform should support at least:

- structured application logs
- health checks
- readiness checks
- metrics where practical
- error tracking
- deployment version visibility
- environment labels
- alerting direction for important failures

### Minimum Observability Questions the System Should Eventually Answer

- Is the service up?
- Is the service ready to serve traffic?
- What version is running?
- Are background jobs failing?
- Are auth flows failing?
- Are critical governance mutations failing?
- Are publication workflows failing?
- Are integrations timing out or misconfigured?

---

## 14. Backup and Recovery Direction

A governance platform must treat records durability seriously.

The deployment strategy should define:

- database backups
- backup frequency
- retention policy
- restore testing expectations
- object storage retention considerations
- recovery procedures for critical services

A production deployment should not depend on “we assume the cloud provider has it covered” as the whole backup strategy.

---

## 15. Release Strategy

A serious release process should eventually include:

- CI validation
- typecheck
- lint
- important tests
- migration review
- staging deployment
- smoke tests
- production deployment
- post-deploy verification

The exact release flow may be simple at first, but it should be intentional.

---

## 16. Rollback Strategy

Every deployment model should think about failure.

The rollback strategy should define:

- what can be rolled back quickly
- what cannot be trivially rolled back
- how migrations affect rollback
- what constitutes a rollback trigger
- who is expected to act
- what post-rollback verification is required

Particular care is required around:

- database migrations
- auth configuration changes
- API contract changes
- publication workflow changes

---

## 17. Minimum Post-Deploy Verification

After a deployment, the platform should eventually verify at minimum:

- web app loads
- API health endpoint responds
- auth redirect/login path behaves as expected
- DB connectivity is healthy
- major app surfaces start correctly
- the CMS is reachable if expected
- worker logs look healthy if a worker is deployed
- critical smoke paths succeed

This should be automated where feasible, but even manual post-deploy verification is better than none if documented clearly.

---

## 18. Deployment Risks to Watch

### Contract Drift
If the API changes without client or contract alignment, deployment may succeed technically while the system fails functionally.

### Auth Misconfiguration
Issuer/redirect/origin mistakes can disable the platform even when the deploy technically “worked.”

### Environment Drift
If staging and production are materially different, verification confidence becomes weak.

### Migration Risk
Poorly reviewed schema changes can create hard-to-recover failures.

### CMS/Governance Boundary Drift
If the wrong deployment surface is treated as the source of truth, institutional correctness erodes.

---

## 19. What This Document Should Eventually Link To

As the platform matures, this document should be complemented by:

- CI/CD workflow documentation
- runbooks
- incident response notes
- database migration procedure docs
- backup/restore procedure docs
- service ownership docs
- release checklist docs

---

## 20. What This Document Does Not Claim

This document does not itself prove that:

- the services are currently deployed
- Terraform already exists
- CI/CD is already wired
- backups are already configured
- rollback automation is already defined
- post-deploy smoke tests already run automatically

It defines the intended deployment architecture and operational expectations for the platform.
