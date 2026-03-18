# Environment Variable Reference

## Purpose

This document lists the main environment variables currently referenced in the Ardtire Platform implementation and the near-term planned variables that should remain stable across future work.

## Root / general

- `NODE_ENV`

## apps/web

Currently referenced:

- `VITE_APP_NAME`
- `VITE_APP_URL`
- `VITE_GOVERNANCE_API_URL`
- `VITE_CMS_URL`
- `VITE_KEYCLOAK_ISSUER_URL`
- `VITE_KEYCLOAK_CLIENT_ID`
- `VITE_DECIDIM_URL`

Notes:
- web currently uses `VITE_GOVERNANCE_API_URL` to bootstrap `@ardtire/governance-sdk`
- Keycloak variables are present as placeholders; full browser OIDC flow is not wired yet

## services/governance-api

Currently referenced:

- `NODE_ENV`
- `GOVERNANCE_API_HOST`
- `GOVERNANCE_API_PORT`
- `GOVERNANCE_API_LOG_LEVEL`
- `DATABASE_URL`
- `KEYCLOAK_ISSUER_URL`
- `KEYCLOAK_AUDIENCE`
- `CORS_ORIGINS`

Notes:
- token verification seam exists but full JWT verification is not yet implemented

## apps/cms

Planned / reserved:

- `CMS_SERVER_URL`
- `CMS_DATABASE_URL`
- `PAYLOAD_SECRET`

## infrastructure / integrations

Planned / referenced in architectural docs:

- `DECIDIM_URL`
- `MEILISEARCH_URL`
- Keycloak admin/bootstrap variables
- Postgres connection variables for governance and CMS databases

## Guidance

1. Do not rename currently implemented variables unless there is a strong reason.
2. Prefer service-local env names over ambiguous global names.
3. Add new variables to this reference as soon as they are introduced.
4. Keep browser-exposed variables prefixed with `VITE_`.
5. Never commit secrets.
