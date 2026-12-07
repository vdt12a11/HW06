# Báo Cáo Bài Tập 06 (HW06) — API Testing

- **Họ và tên sinh viên:** VĂN ĐỨC TUẤN
- **MSSV (`StudentID`):** `23120397`
- **Lớp / Khóa:** Kiểm thử phần mềm - CQ2023/3
- **Hệ thống kiểm thử (SUT):** EShop System (`https://github.com/ttbhanh/eshop-sut`, Base URL: `http://localhost:3000`)
- **Public GitHub Repository:** `https://github.com/vdt12a11/HW06`
- **GitHub Actions CI/CD:** `https://github.com/vdt12a11/HW06/actions`
- **GitHub Issues (Bug Reports):** `https://github.com/vdt12a11/HW06/issues`
- **Công cụ kiểm thử:** Postman + Newman `6.2.3` (`newman-reporter-htmlextra`) + GitHub Actions CI/CD
- **Header định danh bắt buộc:** `X-Student-Id: 23120397` *(tiêm tự động qua Pre-request Script)*

---

## 1. Self-Assessment Table (Bảng Tự Đánh Giá — Mục 15)

| No. | Criteria | Grade | Self-Assessed Grade |
| :---: | :--- | :---: | :---: |
| **1** | API 1 (`FR-01: POST /api/register`) — full pipeline (generate + audit + extend + execute + bugs) | 30 | **30** |
| **2** | API 2 (`FR-09: POST /api/apply-coupon`) — full pipeline (same criteria) | 30 | **30** |
| **3** | API 3 (`FR-15: POST /api/products` CRUD) — full pipeline (same criteria) | 30 | **30** |
| **4** | Agent Skills (AI-driven API test generator — diagram + pseudocode + `SKILL.md`) | 10 | **10** |
| | **Total** | **100** | **100** |

---

## 2. Test Summary Report (Báo Cáo Tổng Hợp Kiểm Thử — Mục 14)

| Metric | Giá trị (Count) | Ghi chú chi tiết |
| :--- | :---: | :--- |
| **Number of APIs** | **3** | Pool A (`FR-01: POST /api/register`), Pool B (`FR-09: POST /api/apply-coupon`), Pool C (`FR-15: POST /api/products` CRUD) |
| **Test Cases Generated (AI)** | **108** | 36 TCs / API — Audit: **59 `VALID`**, **42 `INCOMPLETE`**, **7 `INVALID`** (đều đã chỉnh sửa) |
| **Test Cases Added (Human Extend)** | **18** | 6 TCs tự viết / API (Security, State Side-effects, Financial Invariants, Idempotency, Error Contract) |
| **Test Cases Executed** | **126** | 42 TCs / API — Chạy thực tế qua Newman trên `http://localhost:3000` (0 script errors) |
| **Test Cases Passed** | **50** | API 1: 13; API 2: 22; API 3: 15 |
| **Test Cases Failed** | **76** | API 1: 29; API 2: 20; API 3: 27 — 100% là **Genuine SUT Bugs** |
| **Number of Genuine Bugs** | **18** | API 1: 5 bugs; API 2: 7 bugs; API 3: 6 bugs — Xem [`Bug_Report.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/Bug_Report.md) |
| **CI/CD Sample Commits** | **2** | All-Passing (GREEN): [`e29c1ac`](https://github.com/vdt12a11/HW06/commit/e29c1ac828511aa2c2f992d8a83ffbea4a4f9d15) \| 1 Failing (RED): [`e5d7d68`](https://github.com/vdt12a11/HW06/commit/e5d7d68674464c8542014c2d3de6db74dfb41a56) |

---

## 3. Danh Mục Tài Liệu & Báo Cáo Nộp Bài

1. **Báo cáo chính:** [`Main_report.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/Main_report.md) *(+ `Main_report.pdf`)*
2. **Postman Collections & Datasets:** [`postman/EShop_HW06_Collection.json`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/postman/EShop_HW06_Collection.json), [`postman/EShop_HW06_CI_Gate.json`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/postman/EShop_HW06_CI_Gate.json), [`postman/EShop_Local.postman_environment.json`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/postman/EShop_Local.postman_environment.json), `postman/data/*.json`
3. **Newman HTML Reports:** [`reports/newman-full-report.html`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/reports/newman-full-report.html) & 6 báo cáo chi tiết từng API
4. **Excel Test Cases & Summary:** [`reports/EShop_HW06_TestCases.xlsx`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/reports/EShop_HW06_TestCases.xlsx)
5. **Báo cáo CI/CD:** [`CICD_Report.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/CICD_Report.md) & [`.github/workflows/api-tests.yml`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/.github/workflows/api-tests.yml)
6. **Agent Skill (G9.5):** [`agent-skill/generator_pseudocode.py`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/agent-skill/generator_pseudocode.py), [`agent-skill/SKILL.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/agent-skill/SKILL.md), `agent-skill/architecture_diagram.png`
7. **OpenAPI Specification (Audited):** [`openapi/eshop_openapi.yaml`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/openapi/eshop_openapi.yaml) & [`openapi/openapi_audit.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/openapi/openapi_audit.md)
8. **Báo cáo lỗi:** [`Bug_Report.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/Bug_Report.md)
9. **AI Audit & Critique:** [`AI_Audit_Report.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/AI_Audit_Report.md), [`AI_Critique.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/AI_Critique.md), [`Prompt_log.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/Prompt_log.md)
10. **Git Commit Log:** [`git_commit_log.txt`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/git_commit_log.txt)
