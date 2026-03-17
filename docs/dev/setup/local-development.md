FILE: `docs/setup/local-development.md`

````md
# Local Development

This document describes the intended local-development workflow for the Ardtire Society Civic Governance Platform.

Its purpose is to help a technically competent engineer:

- understand local prerequisites
- configure the required environment
- bring up the major services
- run the primary apps
- troubleshoot common local-development issues

Unless explicitly verified in the current environment, treat this document as the intended local-development contract for the repository rather than proof that every command has already been executed successfully.

---

## 1. Local Development Goals

A local development environment should make it possible to:

- install dependencies deterministically
- run the main application surfaces
- connect to a local or developer-scoped PostgreSQL instance
- connect to Keycloak for auth development
- run the governance API
- run the web app
- run the CMS
- run background jobs if relevant
- inspect and test domain, API, and UI behavior
- run migrations, seeds, and tests

Local development should prioritize coherence and reproducibility over clever optimization.

---

## 2. Recommended Prerequisites

The recommended local development baseline is:

- Node.js 20.x LTS
- pnpm 9.x
- Docker Desktop or a compatible container runtime
- Git
- a POSIX-compatible shell
- PostgreSQL client tools where convenient
- a code editor with TypeScript support

### Strongly Recommended

- `corepack` enabled for pnpm version control
- a local `.nvmrc` or equivalent version manager workflow
- Docker Compose support
- `psql` for database inspection
- `jq` for JSON inspection
- `curl` or HTTPie for API checks

---

## 3. Expected Local Services

A serious local development setup will usually involve some combination of the following:

- PostgreSQL
- Keycloak
- the governance API
- the web application
- Payload CMS
- the worker service
- optional local object-storage emulation if needed
- optional local mail-catching service if email workflows are tested

Whether these services run directly on the host or in containers depends on repo setup and team preference, but the common expectation should be documented and stable.

---

## 4. Repository Setup

### 4.1 Clone the Repository

```bash
git clone <your-repository-url>
cd <your-repository-folder>
````

If the repo URL is not yet established, replace it with the actual project repo later.

### 4.2 Ensure Correct Node and pnpm Versions

```bash
node -v
pnpm -v
```

Recommended target versions:

* Node.js 20.x
* pnpm 9.x

### 4.3 Install Dependencies

```bash
pnpm install
```

If the repo uses workspace filters or postinstall steps, those should be documented in the root `package.json`.

---

## 5. Environment File Strategy

The repository should define a consistent environment-file approach.

A recommended baseline is:

* root `.env`
* root `.env.local`
* app-specific `.env.local` files where necessary
* non-secret example files such as `.env.example` or `.env.local.example`

A common pattern may look like:

```text
.env.example
.env.local

apps/web/.env.local
apps/gov-api/.env.local
apps/cms/.env.local
apps/worker/.env.local
```

Actual filenames should match the implementation in the repo.

### Rule

Never commit real secrets.

Commit only:

* example env files
* placeholder values
* explanatory comments where helpful

See `docs/reference/environment-variables.md` for the full environment reference.

---

## 6. Database Setup

### Option A — Local Dockerized PostgreSQL

A common and recommended path for local development is to run PostgreSQL in Docker.

Example conceptual flow:

```bash
docker compose up -d postgres
```

### Option B — Developer-Scoped Postgres Instance

A developer may instead use:

* a local Postgres installation
* a shared dev database
* a Supabase development environment

If using a remote developer-scoped database, take extra care with:

* destructive migrations
* seed scripts
* test data separation
* credentials hygiene

### Prisma Setup

Once the database is reachable, the expected workflow is typically:

```bash
pnpm prisma generate
pnpm prisma migrate dev
pnpm prisma db seed
```

Actual script names may differ depending on how the repo wraps Prisma commands.

Do not assume these commands work unless they are actually implemented and verified.

---

## 7. Keycloak Setup

The platform assumes Keycloak for authentication and SSO.

A local-development setup should define one of the following approaches clearly:

### Approach A — Local Dockerized Keycloak

Recommended for isolated local development.

### Approach B — Shared Development Keycloak Realm

Useful if the team needs a consistent realm/client configuration.

### Minimum Auth Setup Requirements

Local development should define:

* realm name
* client IDs
* client secrets where required
* redirect URIs
* logout URIs
* web origin rules
* test users or test identity flow direction
* token issuer / auth server URL

The repo should also define how Keycloak configuration is managed:

* manually
* through `apps/auth-config`
* through scripts
* through exported realm config

If the auth configuration is not yet automated, document the manual bootstrap process explicitly.

---

## 8. Running the Main Apps

The exact commands depend on the repo scripts, but the intended local workflow should generally expose commands equivalent to the following:

### Run Everything in Development Mode

```bash
pnpm dev
```

### Run Only the Web App

```bash
pnpm dev:web
```

### Run Only the Governance API

```bash
pnpm dev:api
```

### Run Only the CMS

```bash
pnpm dev:cms
```

### Run Only the Worker

```bash
pnpm dev:worker
```

### Run Type Checking

```bash
pnpm typecheck
```

### Run Linting

```bash
pnpm lint
```

### Run Formatting Check

```bash
pnpm format:check
```

### Run Tests

```bash
pnpm test
```

Actual script names should be kept consistent with the root workspace configuration.

---

## 9. Suggested Local Startup Order

A stable local workflow typically follows this order:

1. start PostgreSQL
2. start Keycloak
3. configure env files
4. install dependencies
5. run migrations
6. run seeds if needed
7. start the governance API
8. start the web app
9. start the CMS
10. start the worker if required
11. verify basic health endpoints and app pages

This reduces confusion when debugging startup problems.

---

## 10. First Local Verification Pass

Once local services are up, verify the following at minimum:

### Infrastructure-Level Checks

* database is reachable
* Keycloak is reachable
* required env variables are loaded
* object-storage config is present if needed
* the app services start without immediate fatal errors

### Application-Level Checks

* web app home page loads
* API health endpoint responds
* CMS admin surface loads
* basic auth redirect flow behaves as expected
* database migrations are applied
* seed data exists if required for development

### Developer Workflow Checks

* typecheck runs
* lint runs
* at least baseline tests run
* logs are understandable
* common failure modes are discoverable

Do not claim these are passing unless actually verified.

---

## 11. Local Data Strategy

A governance platform benefits from explicit local-data strategy.

The local environment should define:

* what seed data exists
* what demo users exist
* which memberships/roles/standing states are preloaded
* what proposals or records exist for testing
* whether test data is deterministic
* whether reseeding is destructive

Recommended characteristics for seed data:

* deterministic
* scenario-based
* safe to reset
* sufficient to exercise member/admin/public flows

---

## 12. Recommended Dev Scripts Contract

The repository should eventually expose a stable set of developer-friendly scripts such as:

* `pnpm dev`
* `pnpm build`
* `pnpm typecheck`
* `pnpm lint`
* `pnpm test`
* `pnpm test:unit`
* `pnpm test:integration`
* `pnpm test:e2e`
* `pnpm db:generate`
* `pnpm db:migrate`
* `pnpm db:seed`
* `pnpm db:reset`
* `pnpm openapi:generate`
* `pnpm openapi:check`

Exact script names may differ, but they should remain discoverable and documented.

---

## 13. Common Local Problems

### Problem: Environment variables are incomplete

Symptoms:

* startup failures
* auth misconfiguration
* DB connection errors
* missing external integration configuration

Response:

* compare local env against `docs/reference/environment-variables.md`
* ensure secrets and non-secrets are separated correctly
* ensure app-specific `.env.local` files are loaded where expected

### Problem: Prisma and database schema drift

Symptoms:

* migration errors
* missing tables
* runtime query failures

Response:

* regenerate Prisma client
* inspect migration state
* verify the correct database is being targeted
* reset or re-seed local data only if safe to do so

### Problem: Keycloak redirect or issuer mismatch

Symptoms:

* broken login redirects
* invalid issuer errors
* CORS or origin issues

Response:

* verify realm/client configuration
* verify redirect URIs
* verify frontend and API base URLs
* verify local hostnames and ports

### Problem: Frontend and API contract drift

Symptoms:

* request/response mismatches
* runtime validation failures
* typed-client breakage

Response:

* regenerate API client if applicable
* re-check OpenAPI outputs
* compare route contracts and client consumption

### Problem: Missing local seed scenarios

Symptoms:

* nothing useful appears in the UI
* routes are inaccessible because all permissions/states are empty

Response:

* add or improve deterministic dev seed data
* include a baseline public/member/admin scenario

---

## 14. Local Development Discipline

To keep local development reliable:

* use the documented Node and pnpm versions
* do not rely on manually remembered env values
* keep migrations intentional
* keep seed data scenario-driven
* prefer reproducible commands over one-off manual fixes
* document every recurring setup step once it becomes known
* do not overstate local verification status

---

## 15. What This Document Does Not Claim

This document does not itself prove that:

* all scripts exist
* all containers are configured
* Keycloak automation is complete
* migrations have been verified
* the local environment is currently healthy

It defines the intended local-development operating model for this repository.

When the implementation becomes real, update this document so it matches the actual developer experience exactly.

````