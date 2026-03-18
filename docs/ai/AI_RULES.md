# AI Rules

These rules apply whenever AI is used to continue work on the Ardtire Platform.

## 1. Architecture Rules

1. Do not invent alternate architecture unless explicitly asked.
2. Governance data is owned only by `services/governance-api`.
3. Editorial content is owned only by `apps/cms`.
4. Authentication is owned only by Keycloak.
5. Civic participation content is owned only by Decidim.
6. Search stores derived data only.
7. The web app is a presentation layer, not a canonical backend.

---

## 2. Code Generation Rules

1. Use strict TypeScript.
2. Prefer modular domain structure:
   - controller
   - service
   - repository
   - schemas
   - mapper
   - types
3. Keep API DTOs separate from internal domain models.
4. Validate external inputs before domain logic runs.
5. Prefer explicit command endpoints for state transitions.
6. Avoid hidden magic and implicit architecture.

---

## 3. Governance Rules

1. Governance workflows must be deterministic.
2. Historical constitutional versions are immutable.
3. Proposal, ballot, and ratification flows must follow the defined lifecycle.
4. Do not bypass state machines.
5. All governance-significant actions should be auditable.
6. Do not let CMS or Decidim mutate governance state.

---

## 4. Monorepo Rules

1. Respect package boundaries.
2. Do not introduce circular dependencies.
3. Shared contracts belong in `packages/contracts`.
4. Shared auth helpers belong in `packages/auth`.
5. Shared config belongs in `packages/config`.
6. Shared UI belongs in `packages/ui`.
7. Do not make apps depend on service internals directly.

---

## 5. Database Rules

1. Governance schema changes must happen through migrations.
2. Use PostgreSQL for governance and CMS.
3. Use UUID primary keys.
4. Enforce integrity with constraints and foreign keys.
5. Preserve audit and historical records.

---

## 6. Auth Rules

1. Use Keycloak with OIDC.
2. Authenticate centrally, authorize locally.
3. Use `sub` as canonical identity key.
4. Do not use email as canonical identity identity.
5. Validate issuer, signature, expiry, and audience for tokens.
6. Do not store secrets in source control.

---

## 7. Web Rules

1. Public routes must remain publicly accessible unless specified otherwise.
2. Member/staff/admin routes must be clearly separated.
3. Route guards improve UX but do not replace backend authorization.
4. Use typed API clients.
5. Do not put governance logic in UI components.

---

## 8. Documentation Rules

1. Keep docs aligned with implementation.
2. Update architecture docs when major design changes occur.
3. Prefer specification-first changes.
4. If implementation conflicts with docs, resolve explicitly rather than drifting silently.

---

## 9. AI Behavior Rules

1. When continuing work, first honor the project context files.
2. Continue the established file order unless explicitly told to change it.
3. Be consistent with prior naming.
4. Prefer small, buildable increments.
5. Do not collapse carefully separated systems into one service for convenience.
