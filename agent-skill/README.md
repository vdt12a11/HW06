# Agent Skill Design — AI-Driven API Test Generator (HW06 Mục 7 — G9.5 Create)

- **Tác giả:** VĂN ĐỨC TUẤN (`23120397`)
- **Các file trong thư mục:**
  - [`generator_pseudocode.py`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/agent-skill/generator_pseudocode.py): Mã giả chi tiết kiến trúc 5 tầng (Python dataclass + 5 stage functions).
  - [`SKILL.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/agent-skill/SKILL.md): Agent Skill tái sử dụng trực tiếp cho Antigravity / AI Coding Agents.
  - `architecture_diagram.png`: **Sơ đồ kiến trúc do sinh viên tự vẽ** *(theo quy định Anti-AI-Cheat Mục 11 — tuyệt đối không dùng AI sinh ảnh)*.

---

## Hướng dẫn tự vẽ Sơ đồ Kiến trúc (`architecture_diagram.png`) bằng Draw.io / Excalidraw

Bạn chỉ cần vẽ theo đúng luồng **5 tầng + Vòng phản hồi Human-in-the-Loop** dưới đây (khớp 100% với `generator_pseudocode.py`), xuất file PNG lưu vào `agent-skill/architecture_diagram.png`:

1. **Khối Input (bên trái):**
   - `OpenAPI 3.0 (eshop_openapi.yaml)` + `SRS / README.md (SEC-01–SEC-07)` + `StudentID (23120397)`
2. **Stage 1 — Spec Parser:**
   - Trích xuất `EndpointModel` (`method`, `path`, `params`, `auth/admin`, `response_schema`).
3. **Stage 2 — 4-Axis Rule Engine (Deterministic):**
   - Tách 4 nhánh song song: `Domain & BVA` | `State Transitions` | `Security (OWASP API Top 10)` | `Schema & NFR (<2s)`.
4. **Stage 3 — Step-by-Step LLM Orchestrator:**
   - Gọi LLM tuần tự 4 prompt chuyên biệt (không gọi 1 prompt chung chung) → sinh **$\ge 35$ Raw Test Cases / API**.
5. **Stage 4 — Audit Gate & Human-in-the-Loop (Vòng lặp kiểm soát):**
   - `Automated Pre-Audit` (bắt lỗi `400 vs 401/403`, email tĩnh/seed `/1` Ordering flake, trường UI thừa) → **Human Review (`VALID`/`INVALID`/`INCOMPLETE`) + Human Extend ($\ge 5$ TCs)**.
6. **Stage 5 — Artifact Exporter & Execution Triage (bên phải):**
   - Xuất 3 đầu ra: `Postman Collection v2.1 (Pre-request X-Student-Id)` + `Data-Driven JSON` + `Excel Workbook`.
   - Chạy qua **Newman / GitHub Actions CI** → Phân loại **Script Defect** (quay lại sửa) vs. **Genuine SUT Bug** (`Bug_Report.md` & GitHub Issues).
