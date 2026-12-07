# AI Audit Report — HW06 API Testing (FIT@HCMUS `[AI-02]`)

- **Họ và tên sinh viên:** VĂN ĐỨC TUẤN
- **MSSV (`StudentID`):** `23120397`
- **Bài tập:** HW06 – API Testing (SUT: EShop — `https://github.com/ttbhanh/eshop-sut`)
- **Tuyên bố sử dụng AI (Mandatory Declaration — Mục 9):**
  > *"I use AI tools for the following tasks: step-by-step API test case generation from EShop specifications (domain partitions, state transitions, security, schema validation), assisting in Postman Collection/Pre-request/Test script authoring, OpenAPI specification drafting, CI/CD workflow setup, and Agent Skill pseudocode design. Every AI-generated artifact is audited, labeled (VALID / INVALID / INCOMPLETE), corrected, and extended by me."*

---

## Bảng Kiểm Toán 5 Cột Chuẩn FIT@HCMUS (Chỉ ghi nhận Test Artifacts thực tế)

| (1) Prompt + Công cụ | (2) Output AI | (3) Verdict | (4) Lý do (ISTQB / OWASP API / API Testing Best Practices) | (5) Bản SV sửa (Human Review & Changes) |
| :--- | :--- | :---: | :--- | :--- |
| **Artifact #1** *(2026-12-07 15:22)*<br>**Tool:** Antigravity (Gemini 4 Neon)<br>**Prompt:** *"Sinh bộ ≥ 35 test cases cho API 1 (`FR-01: POST /api/register`) dựa trên `api_specification.md` và `README.md`, phủ đủ 4 trục: Domain Partitions & BVA, State Transitions, Security (SEC-01–SEC-06 / OWASP API Top 10), và Schema Validation."* | Sinh 36 test cases (`API1-TC01` → `API1-TC36`) tại `test-cases/api1_register_ai_raw.md` (18 Domain/BVA, 5 State, 8 Security, 5 Schema). | **`INCOMPLETE`** *(20 VALID, 14 INCOMPLETE, 2 INVALID)* | 1. **Sai đặc tả HTTP Status (`API1-TC01`):** AI tự đoán `201 Created` thay vì `200 OK` như `api_specification.md` (1.1).<br>2. **Nhầm trường UI sang API (`API1-TC31`):** Đưa `confirmPassword` vào payload API dù backend spec chỉ có `{name, email, password}`.<br>3. **Thiếu Test Isolation (10 TCs — Seminar T07 Slide 14):** Dùng email tĩnh gây `Ordering` flake khi chạy lặp Newman.<br>4. **Weak Assertion (`API1-TC27`):** Gửi `"role":"admin"` nhưng không kiểm tra side-effect xem quyền có thực sự bị nâng không. | Sinh viên kiểm toán toàn bộ 36 TCs tại `test-cases/api1_register_audited.md`: sửa `API1-TC01` thành `200 OK`; thay `API1-TC31` bằng ca `password: null`; chuyển toàn bộ email tạo mới sang biến động `{{$timestamp}}`; chuẩn hóa status trùng email `[400, 409]`; áp dụng 6 tầng assertion (status, body, ajv schema, header, latency `< 2000ms`, side-effects). |
