## FILE: `docs/reference/environment-variables.md`

# Environment Variables Reference

This document defines the expected environment variables for the Ardtire Society Civic Governance Platform.

Its purposes are:

- to make configuration explicit
- to reduce hidden setup knowledge
- to separate secret from non-secret configuration
- to help local, staging, and production environments stay coherent
- to document ownership and usage of config values across apps and packages

Unless explicitly verified in the current environment, treat this document as the intended environment-configuration contract for the repository rather than proof that every variable is already wired.

---

## 1. General Rules

### Rule 1 — Never Commit Real Secrets

Commit only:

- example values
- placeholders
- documentation comments where appropriate

Do not commit real credentials.

### Rule 2 — Keep Naming Consistent

Use clear, uppercase, descriptive names.

Prefer stable naming over ad hoc per-app variation.

### Rule 3 — Separate Secret and Non-Secret Values Mentally

Some values are safe to expose publicly, such as public base URLs. Others are secrets and must never be exposed to the browser or committed to source control.

### Rule 4 — Document Ownership

Each variable should have a clear owner:

- web
- gov-api
- cms
- worker
- shared config
- auth
- infrastructure

### Rule 5 — Document Required vs Optional

Where implementation makes the distinction clear, label variables as:

- required
- optional
- conditionally required

---

## 2. Recommended Environment File Layout

A practical layout may include:

```text
.env.example
.env.local

apps/web/.env.local
apps/gov-api/.env.local
apps/cms/.env.local
apps/worker/.env.local
````

Actual filenames should match the implementation in the repo.

---

## 3. Shared / Global Variables

These are commonly used across more than one service.

### `NODE_ENV`

Purpose:

* runtime mode indicator

Typical values:

* `development`
* `test`
* `production`

Required:

* yes

### `APP_ENV`

Purpose:

* logical environment identifier beyond `NODE_ENV`

Typical values:

* `local`
* `test`
* `staging`
* `production`

Required:

* recommended

### `LOG_LEVEL`

Purpose:

* control log verbosity

Typical values:

* `debug`
* `info`
* `warn`
* `error`

Required:

* recommended

### `TZ`

Purpose:

* timezone consistency for jobs and logs

Typical values:

* `UTC`

Required:

* recommended

---

## 4. URL and Routing Variables

### `PUBLIC_APP_URL`

Purpose:

* canonical public URL for the primary web application

Used by:

* web
* auth redirect config
* email link generation
* API or CMS integration where public URLs are needed

Required:

* yes

Example:

* `http://localhost:3000`

### `PUBLIC_API_URL`

Purpose:

* public or browser-consumable base URL for the governance API when needed

Used by:

* web

Required:

* depends on frontend implementation pattern

Example:

* `http://localhost:4000`

### `INTERNAL_API_URL`

Purpose:

* server-to-server or internal base URL for the governance API

Used by:

* web server-side fetches
* worker
* internal integrations

Required:

* recommended

### `PUBLIC_CMS_URL`

Purpose:

* public or editor-accessible CMS base URL

Used by:

* web
* docs
* editorial tooling

Required:

* conditionally required

### `PUBLIC_AUTH_URL`

Purpose:

* public Keycloak/auth server base URL

Used by:

* web
* auth flows
* docs/config generation

Required:

* yes if Keycloak integration is active

---

## 5. Database Variables

### `DATABASE_URL`

Purpose:

* primary PostgreSQL connection string

Used by:

* gov-api
* db package
* worker
* cms if sharing DB or when needed

Required:

* yes

Secret:

* yes

### `DIRECT_DATABASE_URL`

Purpose:

* direct connection for migrations/admin tasks if separate from pooled URL

Used by:

* Prisma migrate workflows
* admin operations

Required:

* conditionally required

Secret:

* yes

### `SHADOW_DATABASE_URL`

Purpose:

* shadow DB for Prisma migration workflows where needed

Used by:

* Prisma migration tooling

Required:

* conditionally required

Secret:

* yes

---

## 6. Prisma and Database Workflow Variables

### `PRISMA_SCHEMA_PATH`

Purpose:

* optional explicit schema path for Prisma tooling

Used by:

* dev tooling
* scripts

Required:

* optional

### `DB_SEED_MODE`

Purpose:

* controls seeding behavior or seed profile

Typical values:

* `dev`
* `test`
* `minimal`
* `full`

Required:

* optional but useful

---

## 7. Web Application Variables

Variables in this section are typically owned by `apps/web`.

### `PORT`

Purpose:

* local development port for the web application

Required:

* optional

Typical local value:

* `3000`

### `PUBLIC_SITE_NAME`

Purpose:

* public-facing site or platform display name

Required:

* optional but useful

### `PUBLIC_DEFAULT_LOCALE`

Purpose:

* locale default for frontend behavior if localization is implemented

Required:

* optional

### `PUBLIC_ENABLE_ANALYTICS`

Purpose:

* feature flag for frontend analytics behavior

Typical values:

* `true`
* `false`

Required:

* optional

### `PUBLIC_ENABLE_DEVTOOLS`

Purpose:

* frontend debug/devtools behavior where relevant

Required:

* optional

### `SESSION_SECRET`

Purpose:

* session signing/encryption secret if the web app maintains session-layer secrets directly

Required:

* conditionally required depending on auth/session implementation

Secret:

* yes

---

## 8. Governance API Variables

Variables in this section are typically owned by `apps/gov-api`.

### `API_PORT`

Purpose:

* local development port for the governance API

Required:

* optional

Typical local value:

* `4000`

### `API_HOST`

Purpose:

* bind host for local or deployed runtime

Required:

* optional

### `API_CORS_ORIGINS`

Purpose:

* allowed origins for browser-facing API access

Required:

* yes where CORS applies

Format:

* comma-separated list or config-parse format defined by implementation

### `API_RATE_LIMIT_ENABLED`

Purpose:

* whether API rate limiting is active

Required:

* optional

### `API_TRUST_PROXY`

Purpose:

* trust proxy behavior in deployed environments

Required:

* optional

### `API_REQUEST_TIMEOUT_MS`

Purpose:

* request timeout configuration

Required:

* optional

---

## 9. Auth / Keycloak Variables

These are central to the auth integration.

### `KEYCLOAK_BASE_URL`

Purpose:

* Keycloak server base URL

Used by:

* web
* gov-api
* auth package
* auth-config tooling

Required:

* yes

### `KEYCLOAK_REALM`

Purpose:

* realm name used by the platform

Required:

* yes

### `KEYCLOAK_CLIENT_ID_WEB`

Purpose:

* client ID for the web application

Required:

* yes

### `KEYCLOAK_CLIENT_ID_API`

Purpose:

* client ID used by the API where applicable

Required:

* conditionally required

### `KEYCLOAK_CLIENT_SECRET_WEB`

Purpose:

* confidential client secret for the web app if using a confidential flow

Required:

* conditionally required

Secret:

* yes

### `KEYCLOAK_CLIENT_SECRET_API`

Purpose:

* API confidential client secret where applicable

Required:

* conditionally required

Secret:

* yes

### `KEYCLOAK_ISSUER`

Purpose:

* expected token issuer URL

Required:

* yes

### `KEYCLOAK_JWKS_URL`

Purpose:

* JWKS endpoint for token verification if explicitly configured

Required:

* optional if derivable

### `KEYCLOAK_REDIRECT_URI`

Purpose:

* primary login callback URI

Required:

* yes for the relevant auth flow

### `KEYCLOAK_POST_LOGOUT_REDIRECT_URI`

Purpose:

* post-logout redirect target

Required:

* recommended

### `KEYCLOAK_ADMIN_USERNAME`

Purpose:

* administrative bootstrap user for local or scripted realm setup where needed

Required:

* conditionally required

Secret:

* yes

### `KEYCLOAK_ADMIN_PASSWORD`

Purpose:

* administrative bootstrap password for local or scripted realm setup

Required:

* conditionally required

Secret:

* yes

---

## 10. Authorization and Governance Context Variables

These are optional configuration aids, but can be useful.

### `DEFAULT_RULESET_VERSION`

Purpose:

* default governance ruleset version identifier

Used by:

* API
* domain logic
* seed workflows
* tests

Required:

* optional but useful

### `DEFAULT_VISIBILITY_POLICY`

Purpose:

* fallback visibility mode where relevant

Required:

* optional

### `SEED_DEFAULT_ADMIN_EMAIL`

Purpose:

* default admin seed identity

Required:

* optional

### `SEED_DEFAULT_OFFICER_EMAIL`

Purpose:

* default officer seed identity

Required:

* optional

### `SEED_DEFAULT_MEMBER_EMAIL`

Purpose:

* default member seed identity

Required:

* optional

---

## 11. CMS Variables

Variables in this section are typically owned by `apps/cms`.

### `CMS_PORT`

Purpose:

* local CMS port

Required:

* optional

Typical local value:

* `3001`

### `PAYLOAD_SECRET`

Purpose:

* Payload application secret

Required:

* yes

Secret:

* yes

### `PAYLOAD_PUBLIC_SERVER_URL`

Purpose:

* external URL for Payload admin/server behavior

Required:

* recommended

### `PAYLOAD_CONFIG_PATH`

Purpose:

* explicit config path where needed

Required:

* optional

### `PAYLOAD_PUBLIC_PREVIEW_URL`

Purpose:

* preview URL for editorial preview flows

Required:

* optional

### `CMS_DATABASE_URL`

Purpose:

* CMS DB connection if separate from main app DB

Required:

* conditionally required

Secret:

* yes

If the CMS uses the main app DB, prefer documenting that clearly rather than inventing a second URL unnecessarily.

---

## 12. Worker Variables

Variables in this section are typically owned by `apps/worker`.

### `WORKER_ENABLED`

Purpose:

* enable or disable the worker runtime

Required:

* optional

### `WORKER_CONCURRENCY`

Purpose:

* worker concurrency level

Required:

* optional

### `JOB_POLL_INTERVAL_MS`

Purpose:

* polling interval if using a polling model

Required:

* optional

### `CRON_TIMEZONE`

Purpose:

* timezone for scheduled jobs if not using global `TZ`

Required:

* optional

### `WORKER_SHUTDOWN_TIMEOUT_MS`

Purpose:

* graceful shutdown timeout for jobs

Required:

* optional

---

## 13. Object Storage Variables

### `STORAGE_ENDPOINT`

Purpose:

* object-storage endpoint

Required:

* yes if object storage is enabled

### `STORAGE_REGION`

Purpose:

* storage region

Required:

* recommended

### `STORAGE_BUCKET`

Purpose:

* primary bucket/container name

Required:

* yes if object storage is enabled

### `STORAGE_ACCESS_KEY_ID`

Purpose:

* storage access key

Required:

* yes if object storage is enabled

Secret:

* yes

### `STORAGE_SECRET_ACCESS_KEY`

Purpose:

* storage secret key

Required:

* yes if object storage is enabled

Secret:

* yes

### `STORAGE_FORCE_PATH_STYLE`

Purpose:

* compatibility flag often useful for local S3-compatible services

Required:

* optional

Typical values:

* `true`
* `false`

### `PUBLIC_ASSET_BASE_URL`

Purpose:

* public asset delivery base URL where applicable

Required:

* optional

---

## 14. Email and Notification Variables

### `EMAIL_PROVIDER`

Purpose:

* outbound email provider identifier

Typical values:

* `resend`
* `postmark`
* `ses`
* `smtp`

Required:

* yes if email is enabled

### `EMAIL_FROM_ADDRESS`

Purpose:

* default sender address

Required:

* yes if outbound email is enabled

### `EMAIL_FROM_NAME`

Purpose:

* default sender display name

Required:

* optional but recommended

### `EMAIL_REPLY_TO`

Purpose:

* reply-to address where applicable

Required:

* optional

### `EMAIL_API_KEY`

Purpose:

* provider API key

Required:

* yes if provider requires it

Secret:

* yes

### `EMAIL_SUPPRESS_SEND`

Purpose:

* disable real sends in local/test environments

Typical values:

* `true`
* `false`

Required:

* strongly recommended outside production

### `INTERNAL_NOTIFICATION_ENABLED`

Purpose:

* toggle internal notification generation behavior

Required:

* optional

---

## 15. Observability Variables

### `SENTRY_DSN`

Purpose:

* error tracking DSN where used

Required:

* optional but recommended in staging/production

Secret:

* sensitive

### `SENTRY_ENVIRONMENT`

Purpose:

* environment label for Sentry

Required:

* optional

### `SENTRY_RELEASE`

Purpose:

* release identifier for error tracking

Required:

* optional

### `OTEL_EXPORTER_OTLP_ENDPOINT`

Purpose:

* OpenTelemetry export endpoint where used

Required:

* optional

### `METRICS_ENABLED`

Purpose:

* toggle metrics emission

Required:

* optional

### `HEALTHCHECK_LOG_VERBOSE`

Purpose:

* healthcheck log verbosity

Required:

* optional

---

## 16. Decidim Integration Variables

### `DECIDIM_BASE_URL`

Purpose:

* base URL for Decidim integration

Required:

* conditionally required

### `DECIDIM_API_TOKEN`

Purpose:

* token or credential for Decidim integration

Required:

* conditionally required

Secret:

* yes

### `DECIDIM_ORG_ID`

Purpose:

* org or tenant identifier where applicable

Required:

* conditionally required

---

## 17. Security and Hardening Variables

### `COOKIE_SECURE`

Purpose:

* secure-cookie behavior

Typical values:

* `true`
* `false`

Required:

* recommended

### `COOKIE_DOMAIN`

Purpose:

* cookie domain scoping

Required:

* optional

### `SESSION_TTL_SECONDS`

Purpose:

* session expiration policy

Required:

* optional

### `CSRF_PROTECTION_ENABLED`

Purpose:

* CSRF protection toggle where relevant

Required:

* optional but recommended

### `ENCRYPTION_KEY`

Purpose:

* encryption key for sensitive local application cryptography where needed

Required:

* conditionally required

Secret:

* yes

---

## 18. Feature Flag Variables

Feature flags are useful, but should remain disciplined.

Examples:

### `FEATURE_ENABLE_VOTING`

Purpose:

* enable voting workflows

### `FEATURE_ENABLE_DECIDIM_SYNC`

Purpose:

* enable Decidim integration

### `FEATURE_ENABLE_CMS_PREVIEW`

Purpose:

* enable preview workflows

### `FEATURE_ENABLE_AUDIT_EXPORT`

Purpose:

* enable export or reporting functionality

Rule:

* document every feature flag
* remove stale flags
* do not let feature flags become permanent architectural ambiguity

---

## 19. Example Local Non-Secret Values

Illustrative local values might look like:

```env
NODE_ENV=development
APP_ENV=local
PUBLIC_APP_URL=http://localhost:3000
PUBLIC_API_URL=http://localhost:4000
PUBLIC_AUTH_URL=http://localhost:8080
KEYCLOAK_BASE_URL=http://localhost:8080
KEYCLOAK_REALM=ardtire
KEYCLOAK_CLIENT_ID_WEB=ardtire-web
API_PORT=4000
CMS_PORT=3001
EMAIL_SUPPRESS_SEND=true
LOG_LEVEL=debug
TZ=UTC
```

Do not place real secrets in checked-in example files.

---

## 20. Required Documentation Discipline

When adding a new environment variable:

1. add it to environment validation code
2. add it to example env files if appropriate
3. document it here
4. identify whether it is secret or non-secret
5. identify which app/package owns it

This keeps configuration discoverable and reduces hidden setup knowledge.

---

## 21. What This Document Does Not Claim

This document does not itself prove that:

* all variables are already wired into code
* every app already validates its environment
* every example env file already exists
* all integrations are configured in every environment

It defines the intended environment-variable contract the repository should converge toward.

```

If you want, I can next generate a matching `docs/architecture/domain-model.md` and `docs/architecture/state-machines.md` so this doc set has a stronger governance-core backbone.
```
