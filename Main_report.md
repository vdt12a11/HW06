# Báo Cáo Chính Bài Tập 06 (HW06) — API Testing (AI-First)

- **Họ và tên sinh viên:** VĂN ĐỨC TUẤN
- **MSSV (`StudentID`):** `23120397`
- **Lớp / Khóa:** Kiểm thử phần mềm — CQ2023/3 (FIT@HCMUS)
- **Hệ thống kiểm thử (SUT):** EShop System (`https://github.com/ttbhanh/eshop-sut`, Local Base URL: `http://localhost:3000`)
- **Public GitHub Repository:** `https://github.com/vdt12a11/HW06`
- **GitHub Actions CI/CD:** `https://github.com/vdt12a11/HW06/actions`
- **GitHub Issues (Bug Reports):** `https://github.com/vdt12a11/HW06/issues`
- **Công cụ kiểm thử:** Postman + Newman `6.2.3` (`newman-reporter-htmlextra`) + GitHub Actions + Antigravity (Gemini 4 Neon)
- **Header định danh Anti-AI-Cheat:** `X-Student-Id: 23120397` *(tiêm tự động qua Collection Pre-request Script trên 100% request)*

---

## 1. Tổng Quan Phạm Vi & 3 API Đã Chọn (Không Trùng Lặp Nhóm)

Sau khi đối chiếu với phân công thành viên trong nhóm (tránh hoàn toàn `FR-04`, `FR-02`, `FR-10`, `FR-08`, `FR-18`), sinh viên chọn **3 API độc lập** từ 3 Pool A, B, C (bỏ Pool D):

| Pool | Feature | Endpoint chính & Vòng đời kiểm chứng | Số AI TCs | Số Extended TCs | Tổng TCs |
| :---: | :--- | :--- | :---: | :---: | :---: |
| **Pool A** | **FR-01: Account Registration** | `POST /api/register` *(+ side-effect `POST /api/login` & `GET /api/users/me`)* | 36 | 6 | **42** |
| **Pool B** | **FR-09: Discount Coupons** | `POST /api/apply-coupon` *(+ 5 điều kiện C1–C5, BOLA, vòng đời Admin Coupon)* | 36 | 6 | **42** |
| **Pool C** | **FR-15: Admin Product CRUD** | `POST /api/products` *(+ `GET/PUT/DELETE /api/products/:id` & RBAC `FR-12`)* | 36 | 6 | **42** |
| | **TỔNG CỘNG** | **3 APIs (100% không trùng lặp)** | **108** | **18** | **126** |

---

## 2. Phương Pháp Luận AI-First Theo Từng Bước & Kiến Trúc 6 Tầng Assertion

Tuân thủ Mục 2 & Mục 6 của đề bài cùng Slide bài giảng *API Testing (Redesigned)*:
1. **Step-by-Step Prompting (không dùng 1 prompt chung chung):** Mỗi API đi qua 4 bước độc lập, mỗi bước gắn với **1 Git Commit riêng biệt**: `Generate (≥ 35 TCs theo 4 trục)` → `Audit (VALID/INVALID/INCOMPLETE)` → `Extend (≥ 5 TCs tự viết + phân tích nguyên nhân AI bỏ sót)` → `Execute (Postman + Newman + Triage)`.
2. **4 Trục kỹ thuật bắt buộc:** Domain Partitions & BVA, State Transitions & Side-effects, Security (`SEC-01`–`SEC-07` ánh xạ **OWASP API Security Top 10 2023**), và Schema Validation (Contract Testing với OpenAPI 3.0.3 & `ajv`).
3. **6 Tầng Assertion chuẩn (Slide 6 & 9):** (1) HTTP Status Code, (2) Business Body Values & Math Invariants, (3) Strict JSON Schema (`ajv`), (4) Response & Request Headers (`Content-Type: application/json`, `X-Student-Id: 23120397`), (5) Measurable NFR Latency (`< 2000ms`), và (6) State Side-Effects (đọc ngược DB qua `GET`/`login`).

---

## 3. Kết Quả Kiểm Toán AI (Human Audit & Gap Analysis: Before vs. After)

Toàn bộ **108 test cases AI sinh** đã được sinh viên rà soát thủ công đối chiếu với `eshop-sut/README.md` và `api_specification.md`:
- **`VALID`:** **59 TCs** (54.6%)
- **`INCOMPLETE`:** **42 TCs** (38.9%)
- **`INVALID`:** **7 TCs** (6.5%)

### Bảng Tổng Hợp Các Lỗi AI Điển Hình Đã Sửa (Before vs. After)

| Gap ID | Phạm vi | Phân loại | Output AI gốc (Before) | Bản Sinh Viên Sửa (After) | Git Commit |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `GAP-01` | API 1 (`TC01`) | `INVALID` (Spec Mismatch) | Dự đoán `201 Created` cho `POST /api/register` + email tĩnh | Sửa thành **`200 OK`** theo `api_specification.md` (1.1) + email động `{{ts}}` | `29cb865` |
| `GAP-02` | API 1 (`TC31`) | `INVALID` (UI-to-API Hallucination) | Đưa `confirmPassword` (chỉ có trên Form UI) vào payload Backend API | Thay bằng ca kiểm thử `password: null` trên trường bắt buộc của API | `29cb865` |
| `GAP-03` | API 1 (`TC27`) | `INCOMPLETE` (Weak Assertion) | Gửi `"role": "admin"` nhưng chỉ kiểm tra status `200`, không kiểm tra quyền thực tế | Bổ sung `API1-EXT-01` đăng nhập lại và xác minh `user.role !== "admin"` | `da8c7e6` |
| `GAP-04` | API 2 (`TC24`) | `INVALID` (AuthN Status Error) | Dự đoán `400 Bad Request` khi thiếu header `Authorization` (C4/`SEC-02`) | Sửa thành **`401 Unauthorized`** theo OWASP `API2:2023` & Slide 17/24 | `98770df` |
| `GAP-05` | API 2 (11 TCs) | `INCOMPLETE` (Ordering Flake) | Hardcode `user_id: 2` cho nhiều ca `SAVE10`/`BIGBUY` (`max_uses = 1`) | Dùng `pm.sendRequest` trong Pre-request tạo user cô lập cho từng iteration | `44f1603` |
| `GAP-06` | API 2 (`Setup`) | Script Defect (Variable Shadowing) | Lưu `pm.collectionVariables.set('adminToken', ...)` bị biến rỗng Environment đè | Đổi sang `pm.environment.set('adminToken', ...)` → 0 script errors | `44f1603` |
| `GAP-07` | API 3 (`TC20–21`) | `INVALID` (Seed Data Destruction) | Gọi thẳng `PUT/DELETE /api/products/1` xóa mất sản phẩm mẫu #1 | Tạo sản phẩm tạm `{{createdProductId}}`, snapshot #1 trước/sau `PUT`, xóa sau test | `5d9a79f` |
| `GAP-08` | API 3 (`TC26`) | `INVALID` (RBAC Status Error) | Dự đoán `400` khi user thường gọi `POST /api/products` | Sửa thành **`403 Forbidden`** theo `FR-12`/`SEC-03`/`API5:2023` | `5d9a79f` |
| `GAP-09` | OpenAPI Spec | `INCOMPLETE` (Missing Paths) | Chỉ có 3 path chính, thiếu header `X-Student-Id` và các endpoint side-effect | Bổ sung `components.parameters` + `/login`, `/users/me`, `/admin/coupons` | `2177b26` |

---

## 4. Danh Sách Các Tính Năng Postman & Newman Đã Khai Thác (Mục 6)

1. **Collections & Nested Folders:** Tổ chức [EShop_HW06_Collection.json](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/postman/EShop_HW06_Collection.json) thành 6 folder tách biệt rõ **Data-Driven** vs. **State/Security/Protocol** cho cả 3 API + bộ [EShop_HW06_CI_Gate.json](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/postman/EShop_HW06_CI_Gate.json) cho CI/CD.
2. **Environments & Variable Scopes:** Dùng [EShop_Local.postman_environment.json](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/postman/EShop_Local.postman_environment.json) (`baseUrl`, `studentId`, `adminToken`, `userToken` dạng `secret`) kết hợp Collection Variables và Iteration Data Variables.
3. **Collection-Level Pre-request Script (Anti-AI-Cheat):** Tự động tiêm `X-Student-Id: 23120397` và `X-Correlation-ID` trên mọi request và log ra console (`[HW06-23120397] X-Student-Id: 23120397`).
4. **Programmatic HTTP Calls (`pm.sendRequest`):** Tự động đăng ký + đăng nhập user cô lập trong Pre-request của API 2 và tự động gọi `DELETE /api/products/:id` dọn dẹp DB trong Test Script của API 3.
5. **Data-Driven Testing (`-d` JSON Datasets):** 3 bộ dữ liệu tách rời (`api1_register_data.json` 35 rows, `api2_coupon_data.json` 33 rows, `api3_products_data.json` 29 rows).
6. **Contract Testing với `ajv` JSON Schema:** Validate cấu trúc JSON phản hồi trực tiếp trong Postman Test Scripts.
7. **Newman CLI & `htmlextra` HTML Reporter:** Xuất đầy đủ 7 file HTML report thực tế (`newman-full-report.html` và 6 báo cáo theo từng API/folder).
8. **CI/CD Automation (GitHub Actions):** Chạy Newman tự động trên mỗi push/PR kèm `actions/upload-artifact@v4`.

---

## 5. Kết Quả Thực Thi Thực Tế & Triage Lỗi SUT (126 TCs → 18 Genuine Bugs)

| API / Feature | Executed | Passed | Failed (SUT Bugs) | Genuine Bugs | Lỗi nổi bật (đặc biệt lỗi AI bỏ sót) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **API 1 (`FR-01` Register)** | 42 | 13 | 29 | **5** | Thiếu validation toàn diện; trùng email; **lộ `password` ở `/users/me` (`EXT-06`)**; lộ stack trace HTML (`EXT-02`); crash `500` với `text/plain` (`EXT-04`). |
| **API 2 (`FR-09` Coupon)** | 42 | 22 | 20 | **7** | Công thức `percent` trả **`-4,500,000`**; off-by-one `>` ở `min_order_amount`; thiếu JWT `401`; không giới hạn `max_uses`; BOLA `user_id`; **`final_amount = -400,000₫` (`EXT-01`)**; stack trace & crash `500`. |
| **API 3 (`FR-15` Products)** | 42 | 15 | 27 | **6** | Thiếu hoàn toàn JWT & RBAC Admin trên `POST/PUT/DELETE`; thiếu validation trên cả **`PUT` (`EXT-02`)**; lưu XSS/`javascript:` URI; trả `200` thay vì `404` kể cả **Double-Delete (`EXT-01`)**; stack trace & crash `500`. |
| **TỔNG CỘNG** | **126** | **50** | **76** | **18** | Chi tiết từng lỗi xem tại [`Bug_Report.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/Bug_Report.md) và GitHub Issues. |

---

## 6. Tóm Tắt CI/CD & Agent Skill (G9.5 Create)

- **CI/CD (GitHub Actions):** Cấu hình chi tiết tại [`.github/workflows/api-tests.yml`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/.github/workflows/api-tests.yml) và báo cáo tại [`CICD_Report.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/CICD_Report.md).
  - **Sample Commit A (All-Passing — GREEN):** `e29c1ac` (`https://github.com/vdt12a11/HW06/commit/e29c1ac828511aa2c2f992d8a83ffbea4a4f9d15`)
  - **Sample Commit B (1 Failing Test — RED):** `e5d7d68` (`https://github.com/vdt12a11/HW06/commit/e5d7d68674464c8542014c2d3de6db74dfb41a56`) — bật test hồi quy RBAC `CI-10` phơi bày `BUG-API3-01`.
- **Agent Skill (AI-Driven API Test Generator — 10 điểm):** Kiến trúc 5 tầng (`SpecParser` → `4-Axis Rule Engine` → `Step-by-Step LLM Orchestrator` → `Audit Gate` → `ArtifactExporter`), xem mã giả tại [`agent-skill/generator_pseudocode.py`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/agent-skill/generator_pseudocode.py), skill tái sử dụng tại [`agent-skill/SKILL.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/agent-skill/SKILL.md), và sơ đồ tự vẽ tại `agent-skill/architecture_diagram.png`.

---

## 7. Bằng Chứng Thực Thi Thực Tế (Anti-AI-Cheat & Screenshots)

### 7.1. Pre-request Script `X-Student-Id: 23120397` & Newman Local (`localhost:3000`)
![Newman Console X-Student-Id Part 1](screenshots/console_student_id_1.jpg)
![Newman Console X-Student-Id Part 2](screenshots/console_student_id_2.jpg)

### 7.2. GitHub Actions CI/CD (Sample Commit A Green vs. Sample Commit B Red)
![GitHub Actions Overview](screenshots/ci_actions_overview.jpg)
![GitHub Actions Pass Run](screenshots/ci_pass_run.png)
![GitHub Actions Fail Run](screenshots/ci_fail_run.png)

### 7.3. GitHub Issues (18 Genuine SUT Bugs kèm Screenshots)
![GitHub Issues List](screenshots/github_issues.png)

### 7.4. Sơ Đồ Kiến Trúc Agent Skill (Sinh viên tự vẽ — G9.5 Create)
![Agent Skill Self-Drawn Architecture Diagram](agent-skill/architecture_diagram.png)

---

## 8. Phụ Lục Đính Kèm
- [`AI_Audit_Report.md`](AI_Audit_Report.md) & `AI_Audit_Report.pdf` (Bảng Kiểm toán 5 cột FIT@HCMUS — 11 Artifacts)
- [`AI_Critique.md`](AI_Critique.md) & `AI_Critique.pdf` (234 từ — đúng quy định 200–300 từ)
- [`Bug_Report.md`](Bug_Report.md) & [`Bug_report_link_git_hub.txt`](Bug_report_link_git_hub.txt) (18 lỗi thật của EShop SUT kèm 18 GitHub Issues)
- [`CICD_Report.md`](CICD_Report.md) & [`.github/workflows/api-tests.yml`](.github/workflows/api-tests.yml)
- [`reports/EShop_HW06_TestCases.xlsx`](reports/EShop_HW06_TestCases.xlsx) (Workbook 4 sheets tổng hợp 126 TCs)
- [`openapi/eshop_openapi.yaml`](openapi/eshop_openapi.yaml) & [`openapi/openapi_audit.md`](openapi/openapi_audit.md)
- [`git_commit_log.txt`](git_commit_log.txt)
