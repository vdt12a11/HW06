---
name: eshop-api-test-generator
description: >
  Reusable AI-First API Test Generator & Auditor skill for REST APIs (EShop SUT).
  Given an OpenAPI 3.0 YAML or Markdown API specification, generates >= 35 test cases
  per endpoint step-by-step across 4 axes (Domain/BVA, State Transitions, Security
  OWASP API Top 10, Schema Validation), performs automated + human audit (VALID/INVALID/INCOMPLETE),
  extends blind spots, exports Postman v2.1 + Newman data files with X-Student-Id header,
  and triages execution failures into Script Defects vs. Genuine SUT Bugs.
---

# EShop AI-Driven API Test Generator Skill

## When to Use
Activate this skill whenever you need to design, audit, automate, and execute a full REST API test suite from an API specification (`openapi.yaml` or `api_specification.md`).

## Inputs Required
1. **API Specification:** `openapi/eshop_openapi.yaml` or `api_specification.md` + `README.md`.
2. **Target Endpoints:** Selected endpoints (e.g., 1 per Pool A/B/C).
3. **Attribution Metadata:** `StudentID` (injected into every request via `X-Student-Id`).

## Mandatory 5-Stage Procedure

### Stage 1 — Parse Specification & Map Rules
- Extract HTTP method, path, required/optional parameters, data types, min/max bounds, auth requirements (`JWT` / `role = admin`), and business rules.
- Map security requirements to **OWASP API Security Top 10 (2023)** (`API1` BOLA, `API2` AuthN, `API3` BOPLA/Mass Assignment, `API5` BFLA/RBAC, `API7` SSRF, `API8` Stack-Trace Leakage).

### Stage 2 — Step-by-Step Test Generation (Target $\ge 35$ TCs / API)
Never use a single generic prompt. Generate sequentially in 4 focused passes:
1. **Pass 1 — Domain Partitions & BVA ($\sim 18$ TCs):** Valid EP, Unicode, min/max boundaries, `min-1`/`max+1`, empty, whitespace, missing, null, type confusion.
2. **Pass 2 — State Transitions & Side-Effects ($\sim 5$ TCs):** Create → Read-back, Update isolation, Delete → `404`, quota limits, rollback on failed create.
3. **Pass 3 — Security ($\sim 8$ TCs):** Missing/invalid JWT (`401`), RBAC non-admin (`403`), BOLA/IDOR (`403`), SQLi, XSS, Mass Assignment, SSRF.
4. **Pass 4 — Schema & NFR Contract ($\sim 5$ TCs):** Strict `ajv` JSON Schema, Error Contract (no `stack`), `Content-Type: application/json`, Latency `< 2000ms`.

### Stage 3 — Automated Pre-Audit & Human Review
Label every AI-generated test case `VALID`, `INVALID`, or `INCOMPLETE`:
- Flag **HTTP status mistakes** (`201` vs spec `200`, `400` vs `401`/`403`).
- Flag **UI-to-API hallucinations** (e.g., `confirmPassword` not in backend spec).
- Flag **Ordering Flakes**: replace static emails/IDs with dynamic `{{ts}}` / `pm.sendRequest` isolated users; never mutate/delete seed resource `/1`.
- Flag **Weak Assertions**: upgrade every request to 6-layer assertions (Status, Body, Schema, Headers, Latency, Side-effects).

### Stage 4 — Human Extension ($\ge 5$ TCs / API)
Explicitly add high-value blind-spot tests AI misses:
- Multi-step side-effect verification (e.g., `register → login → /users/me` for `SEC-01` password leak).
- Financial/math invariants (`final_amount >= 0`, floating-point precision).
- Idempotency retries (Double-Delete, duplicate canonicalized email).
- HTTP Protocol & Middleware tests (Malformed JSON stack trace, `Content-Type: text/plain`).

### Stage 5 — Export, Execute (Newman) & Triage
1. Export Postman Collection v2.1 with Collection-level Pre-request Script injecting `X-Student-Id` and logging to console.
2. Execute via Newman (`htmlextra` reporter) against local SUT (`http://localhost:3000`).
3. **Triage:** Fix **Script Defects** (e.g., Postman variable scope shadowing) and re-run; **NEVER** weaken assertions for **Genuine SUT Bugs** — report them with screenshots in `Bug_Report.md` & GitHub Issues.
