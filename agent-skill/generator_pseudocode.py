"""
HW06 — Agent Skill (G9.5 Create): AI-Driven API Test Generator for EShop SUT
Author: VAN DUC TUAN (StudentID: 23120397)

Architecture: 5-Stage Pipeline
  Stage 1: SpecParser               (OpenAPI 3.0 YAML / Markdown Spec -> EndpointModel)
  Stage 2: AxisRuleEngine           (Deterministic 4-Axis Plan: Domain/BVA, State, Security, Schema)
  Stage 3: StepByStepLLMOrchestrator (4 Targeted Prompts per Endpoint -> >= 35 Raw TCs)
  Stage 4: AutomatedAuditGate       (Static Rules + Human-in-the-Loop Audit: VALID/INVALID/INCOMPLETE)
  Stage 5: ArtifactExporter         (Postman v2.1 + Data JSON + Excel + X-Student-Id Pre-request)
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import json


@dataclass
class ParameterSpec:
    name: str
    param_type: str              # string | integer | number | boolean | object
    required: bool = True
    min_length: Optional[int] = None
    max_length: Optional[int] = None
    minimum: Optional[float] = None
    exclusive_minimum: Optional[float] = None
    fmt: Optional[str] = None    # email | uri | date


@dataclass
class EndpointModel:
    method: str                  # GET | POST | PUT | DELETE
    path: str                    # e.g., /api/register, /api/apply-coupon, /api/products
    feature_id: str              # e.g., FR-01, FR-09, FR-15
    requires_auth: bool = False
    requires_admin: bool = False
    params: List[ParameterSpec] = field(default_factory=list)
    success_statuses: List[int] = field(default_factory=lambda: [200])
    response_schema: Dict[str, Any] = field(default_factory=dict)
    business_rules: List[str] = field(default_factory=list)


@dataclass
class TestCase:
    tc_id: str
    title: str
    axis: str                    # Domain | State | Security | Schema | Extended
    method: str
    path: str
    headers: Dict[str, str]
    payload: Any
    expected_statuses: List[int]
    assertions: List[str]
    audit_verdict: str = "PENDING"      # VALID | INVALID | INCOMPLETE
    audit_notes: str = ""


# =============================================================================
# STAGE 1: SPEC PARSER (OpenAPI 3.0 YAML / Markdown -> EndpointModel[])
# =============================================================================
def parse_api_spec(spec_path: str) -> List[EndpointModel]:
    """
    Parses openapi/eshop_openapi.yaml (or api_specification.md + README.md)
    into structured EndpointModel objects with schema constraints & auth metadata.
    """
    # PSEUDOCODE:
    # raw_spec = load_yaml_or_markdown(spec_path)
    # endpoints = []
    # for path, methods in raw_spec["paths"].items():
    #     for method, op in methods.items():
    #         params = extract_parameters_and_body_schema(op)
    #         requires_auth = bool(op.get("security"))
    #         requires_admin = "admin" in op.get("summary", "").lower() or "/admin/" in path
    #         endpoints.append(EndpointModel(method, path, op["summary"], requires_auth, requires_admin, params, ...))
    # return endpoints
    raise NotImplementedError("Implemented as pseudocode blueprint for HW06 Section 7.")


# =============================================================================
# STAGE 2: DETERMINISTIC 4-AXIS RULE ENGINE (Ensures >= 35 Cases Coverage)
# =============================================================================
def build_four_axis_plan(ep: EndpointModel) -> Dict[str, List[str]]:
    """
    Deterministically computes test obligations across all 4 required axes
    BEFORE calling any LLM so the AI never skips BVA, RBAC, BOLA, or Schema.
    """
    plan = {
        "domain_bva": [],
        "state_transitions": [],
        "security_owasp": [],
        "schema_contract": []
    }

    # Axis 1: Domain Partitions & BVA on every parameter
    for p in ep.params:
        plan["domain_bva"].append(f"Valid EP for '{p.name}' ({p.param_type})")
        if p.required:
            plan["domain_bva"].extend([
                f"Missing required field '{p.name}' -> 400",
                f"Null value for '{p.name}' -> 400",
                f"Wrong data type (Type Confusion) for '{p.name}' -> 400",
            ])
        if p.param_type == "string":
            plan["domain_bva"].extend([
                f"Empty string '' and whitespace-only '   ' for '{p.name}' -> 400",
                f"Unicode / Zero-width space '\\u200B' for '{p.name}'",
            ])
            if p.min_length:
                plan["domain_bva"].append(f"BVA min_length={p.min_length} and min-1={p.min_length - 1}")
            if p.max_length:
                plan["domain_bva"].append(f"BVA max_length={p.max_length} and max+1={p.max_length + 1}")
        if p.param_type in ("integer", "number"):
            plan["domain_bva"].append(f"BVA zero (0), negative (-1), and large boundary for '{p.name}'")

    # Axis 2: State Transitions & Side-Effects (Slide 9)
    if ep.method == "POST":
        plan["state_transitions"].extend([
            "Create -> Read-back GET/Login side-effect verification",
            "Duplicate / Idempotency retry check (Slide 19)",
            "Failed creation rollback verification (no partial DB record)"
        ])
    if ep.method in ("PUT", "DELETE"):
        plan["state_transitions"].extend([
            "Non-existent resource ID (999999) -> 404",
            "Sibling resource isolation check after PUT",
            "Double-DELETE idempotency -> 2nd call returns 404"
        ])

    # Axis 3: Security (SEC-01..SEC-07 + OWASP API Security Top 10 2023)
    if ep.requires_auth:
        plan["security_owasp"].extend([
            "API2:2023 / SEC-02: Missing Authorization header -> 401",
            "API2:2023 / SEC-02: Invalid/tampered JWT token -> 401",
            "API1:2023 BOLA/IDOR: Cross-user object/user_id impersonation -> 403",
        ])
    if ep.requires_admin:
        plan["security_owasp"].append("API5:2023 / SEC-03: Regular user calling Admin endpoint -> 403")
    plan["security_owasp"].extend([
        "SEC-05 SQL Injection payloads in string parameters",
        "SEC-04 Stored/Reflected XSS payloads",
        "API3:2023 BOPLA / Mass Assignment (role='admin', id=1, price=0)",
        "API8:2023 Malformed JSON stack-trace leakage check & text/plain Content-Type check",
    ])

    # Axis 4: Schema & NFR Contract (Slide 6)
    plan["schema_contract"].extend([
        "Strict JSON Schema validation (ajv) on 2xx response",
        "Standardized Error Contract (error/message string, no stack field)",
        "Header Content-Type: application/json & X-Student-Id verification",
        "NFR Performance Latency < 2000ms on every request"
    ])
    return plan


# =============================================================================
# STAGE 3: STEP-BY-STEP LLM PROMPT ORCHESTRATOR (Anti-Generic-Prompting)
# =============================================================================
def generate_tests_step_by_step(ep: EndpointModel, plan: Dict[str, List[str]], llm_client: Any) -> List[TestCase]:
    """
    Drives the LLM in 4 sequential, focused prompts (one per axis) rather than
    a single generic prompt, ensuring >= 35 structured test cases per endpoint.
    """
    raw_cases: List[TestCase] = []
    for axis_name, obligations in plan.items():
        prompt = f"""
        Target Endpoint: {ep.method} {ep.path} ({ep.feature_id})
        Axis: {axis_name}
        Mandatory Coverage Obligations: {json.dumps(obligations, ensure_ascii=False)}
        Rules:
          - Use dynamic placeholders ({{ts}}, {{uid}}) for any unique fields to prevent Ordering flakes.
          - Return strictly valid JSON array of TestCase objects.
        """
        # batch = llm_client.generate_json(prompt)
        # raw_cases.extend(batch)
    return raw_cases


# =============================================================================
# STAGE 4: AUTOMATED AUDIT GATE + HUMAN REVIEW CHECKLIST
# =============================================================================
def audit_generated_cases(raw_cases: List[TestCase], ep: EndpointModel) -> List[TestCase]:
    """
    Static pre-audit catches common AI mistakes before human sign-off:
      1. Status code mismatch against OpenAPI spec (e.g., 201 vs 200, 400 vs 401/403).
      2. Hardcoded static emails / user_ids / seed IDs (id=1) causing Ordering flakes.
      3. Hallucinated UI-only fields (e.g., confirmPassword) not present in API spec.
      4. Missing 6-layer assertions (status, body, schema, headers, latency, side-effect).
    """
    spec_fields = {p.name for p in ep.params}
    for tc in raw_cases:
        issues = []

        # Check 1: AuthN / RBAC status code hygiene (Slide 17 & 24)
        if "missing authorization" in tc.title.lower() and 401 not in tc.expected_statuses:
            issues.append("INVALID: Missing JWT must expect 401 Unauthorized, not 400.")
            tc.expected_statuses = [401]
        if "regular user" in tc.title.lower() and ep.requires_admin and 403 not in tc.expected_statuses:
            issues.append("INVALID: Non-admin RBAC violation must expect 403 Forbidden.")
            tc.expected_statuses = [403]

        # Check 2: Ordering Flake / Seed Destruction check (Seminar T07 Slide 14)
        if tc.method in ("PUT", "DELETE") and tc.path.endswith("/1"):
            issues.append("INVALID: Never mutate/delete seed resource /1; use disposable {{createdId}}.")
            tc.path = tc.path.replace("/1", "/{{createdId}}")

        # Check 3: Hallucinated UI fields
        if isinstance(tc.payload, dict) and "confirmPassword" in tc.payload and "confirmPassword" not in spec_fields:
            issues.append("INVALID: UI-only field 'confirmPassword' not defined in backend API spec.")

        # Check 4: Enforce 6-layer assertions
        if "latency < 2000ms" not in " ".join(tc.assertions).lower():
            tc.assertions.append("NFR Latency < 2000ms")
            issues.append("INCOMPLETE: Added missing NFR latency assertion.")

        if any(i.startswith("INVALID") for i in issues):
            tc.audit_verdict = "INVALID (Auto-Flagged -> Refined)"
        elif issues:
            tc.audit_verdict = "INCOMPLETE (Auto-Flagged -> Refined)"
        else:
            tc.audit_verdict = "VALID"
        tc.audit_notes = "; ".join(issues)

    return raw_cases


# =============================================================================
# STAGE 5: ARTIFACT EXPORTER (Postman v2.1 + Data JSON + Excel + X-Student-Id)
# =============================================================================
def export_postman_collection(student_id: str, endpoints_cases: Dict[str, List[TestCase]]) -> Dict[str, Any]:
    """
    Exports audited & human-extended test cases into a runnable Postman v2.1 Collection
    with mandatory Collection-level Pre-request Script injecting X-Student-Id.
    """
    return {
        "info": {
            "name": f"Auto-Generated API Test Suite ({student_id})",
            "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
        },
        "event": [
            {
                "listen": "prerequest",
                "script": {
                    "type": "text/javascript",
                    "exec": [
                        f"pm.request.headers.upsert({{ key: 'X-Student-Id', value: '{student_id}' }});",
                        f"console.log('[HW06] X-Student-Id: {student_id} | ' + pm.info.requestName);"
                    ]
                }
            }
        ],
        "item": [
            # Folders per endpoint: (Data-Driven) + (State & Security)
        ]
    }
