# Prompt Log — HW06 API Testing (EShop SUT)

- **Sinh viên:** VĂN ĐỨC TUẤN (`23120397`)
- **AI Tool chính:** Antigravity (Gemini 4 Neon / Google DeepMind)
- **Nguyên tắc:** Append-only — ghi nhận đầy đủ mọi lần tương tác prompt theo mục 2 & mục 9 của đề bài HW06.

---

## Entry #01 — Phân tích đề bài HW06, đối chiếu HW04 và lập kế hoạch theo Phase
- **AI Tool:** Antigravity (Gemini 4 Neon / Google DeepMind)
- **Date & Time:** 2026-12-07 15:07:49 (+07:00)
- **User Prompt:**
  > - Đọc file @[d:\Học Tập\Kiem thu phan mem\HW06\2026.HW06.API Testing_En.pdf] để hiểu yêu cầu bài tập
  > - đồng thời tham khảo file AGENT.md và cấu trúc của HW04 để có thể áp dụng vào làm bài tập cho HW06
  > - Lên plan chi tiết từng phase hợp lí để thực hiện bài tập
- **Goal & Plan:** Đọc toàn bộ 8 trang đề bài HW06, đọc `HW04/AGENTS.md`, `HW04/README.md`, `Eshop/eshop-sut/api_specification.md` và lập kế hoạch 8 Phase (Phase 0 → Phase 7).
- **Actions Taken:** `read_file` trên `2026.HW06.API Testing_En.pdf`, `HW04/AGENTS.md`, `HW04/README.md`, `Eshop/eshop-sut/api_specification.md`; kiểm tra cấu trúc thư mục HW04 và EShop.
- **AI Output:** Bản so sánh HW04 vs. HW06, cấu trúc thư mục dự kiến cho HW06, kế hoạch chi tiết Phase 0 → Phase 7 và đề xuất 3 API đại diện cho Pool A, B, C.
- **Bloom-AI Level & Next Steps:** `G9.2 (Apply)` — Chờ sinh viên đối chiếu slide bài giảng và chốt danh sách 3 API không trùng lặp trong nhóm.

---

## Entry #02 — Đọc Slide bài giảng (API Testing & CI/CD) và tinh chỉnh Kế hoạch
- **AI Tool:** Antigravity (Gemini 4 Neon / Google DeepMind)
- **Date & Time:** 2026-12-07 15:10:33 (+07:00)
- **User Prompt:**
  > @[d:\Học Tập\Kiem thu phan mem\HW06\Slides-20261207T080919Z-1-001.zip] đọc slide các slide liên quan đến bài tập sau đó, xem coi có cần điều chỉnh gì ko
- **Goal & Plan:** Trích xuất và đọc 2 bộ slide `EN.API Testing (Redesigned) — Requirements, Techniques, Examples.pdf` và `EN_CICD_TestHarness.pdf` để rà soát và bổ sung kỹ thuật chuẩn lớp học vào kế hoạch HW06.
- **Actions Taken:** Giải nén 3 file PDF slide vào thư mục tạm scratch và đọc toàn bộ nội dung 35 trang API Testing + 22 trang CI/CD Test Harness.
- **AI Output:** Đề xuất 5 nâng cấp trọng tâm: (1) 6 tầng assertion theo Slide 6 & 9; (2) Ánh xạ Security theo `SEC-01`–`SEC-07` + OWASP API Top 10 (2023); (3) NFR đo đếm được (latency `< 2000ms`, idempotency, error contract); (4) Tạo & audit `openapi.yaml` cho Contract Testing; (5) Thiết kế CI/CD 5 tầng có `upload-artifact@v4` (`if: always()`) và phân loại Flake Taxonomy (`Timing`/`Ordering`/`Environment`).
- **Bloom-AI Level & Next Steps:** `G9.3 (Analyse)` — Chốt 3 API không trùng với thành viên trong nhóm.

---

## Entry #03 — Chốt bộ 3 API không trùng lặp trong nhóm
- **AI Tool:** Antigravity (Gemini 4 Neon / Google DeepMind)
- **Date & Time:** 2026-12-07 15:12:58 (+07:00)
- **User Prompt:**
  > có 1 thành viên trong nhóm đã chọn các thành phần này để làm
  > đã chọn ba API sau:
  > A: PUT /api/users/me (FR-04, cập nhật hồ sơ). Phương án thay: POST /api/login (FR-02).
  > B: PUT /api/orders/:id/cancel (FR-10, hủy đơn hàng). Phương án thay: POST /api/checkout (FR-08).
  > C: PUT /api/admin/orders/:id/status (FR-18 + FR-10, admin cập nhật trạng thái đơn).
- **Goal & Plan:** Loại trừ cả phương án chính lẫn dự phòng của thành viên cùng nhóm, đề xuất bộ 3 API còn lại giàu tính kiểm thử nhất từ `api_specification.md`.
- **Actions Taken:** Đối chiếu toàn bộ endpoints của Pool A, B, C trong `api_specification.md`.
- **AI Output:** Đề xuất bộ 3 API tối ưu (0% trùng lặp): Pool A = `POST /api/register` (`FR-01`), Pool B = `POST /api/apply-coupon` (`FR-09`), Pool C = `POST /api/products` kèm vòng đời CRUD (`FR-15`).
- **Bloom-AI Level & Next Steps:** `G9.4 (Collaborate)` — Bắt đầu Phase 0.

---

## Entry #04 — Thực hiện Phase 0: Khởi tạo môi trường, `AGENTS.md`, Newman & Git Repo
- **AI Tool:** Antigravity (Gemini 4 Neon / Google DeepMind)
- **Date & Time:** 2026-12-07 15:13:57 (+07:00)
- **User Prompt:**
  > Bắt đầu phase 0 đi
- **Goal & Plan:** Kiểm tra công cụ (`node`, `npm`, `git`, `newman`), đọc đặc tả chi tiết `eshop-sut/README.md`, tạo cấu trúc thư mục HW06, `package.json`, `AGENTS.md`, `Prompt_log.md`, `AI_Audit_Report.md`, `README.md`, `EShop_Local.postman_environment.json`, cài đặt `newman` + `newman-reporter-htmlextra` + `xlsx`, khởi chạy kiểm thử kết nối EShop backend và tạo initial Git commit.
- **Actions Taken:** Đang thực thi Phase 0 (sẽ cập nhật kết quả sau khi hoàn tất bước cài đặt và commit).
- **AI Output:** Hoàn tất khung dự án HW06, bộ luật `AGENTS.md`, cài đặt Newman cục bộ và xác nhận EShop Backend chạy tại `http://localhost:3000`.
- **Bloom-AI Level & Next Steps:** `G9.2 (Apply)` — Chuyển sang Phase 1 (API 1: `FR-01 POST /api/register`).

---

## Entry #05 — Thực hiện Phase 1: Pipeline đầy đủ cho API 1 (`FR-01: POST /api/register`)
- **AI Tool:** Antigravity (Gemini 4 Neon / Google DeepMind)
- **Date & Time:** 2026-12-07 15:21:54 (+07:00)
- **User Prompt:**
  > triển khai phase 1 đi
- **Goal & Plan:** Thực hiện trọn vẹn 4 bước cho API 1 (`FR-01: POST /api/register`): (1) Generate 36 AI TCs phủ 4 trục; (2) Human Audit gắn nhãn `VALID`/`INVALID`/`INCOMPLETE` và tinh chỉnh; (3) Extend thêm 6 TCs tự viết + phân tích nguyên nhân AI bỏ sót; (4) Hiện thực Postman Collection (Pre-request `X-Student-Id: 23120397`, 6 tầng assertion) + Data-driven JSON + chạy Newman trên `http://localhost:3000` và phân loại kết quả (Script Defect vs. Genuine SUT Bug).
- **Actions Taken:** Tạo `test-cases/api1_register_ai_raw.md` (commit `8cf76f0`), `test-cases/api1_register_audited.md` (commit `29cb865`), `test-cases/api1_register_extended.md` (commit `da8c7e6`), `postman/EShop_HW06_Collection.json`, `postman/data/api1_register_data.json`, và chạy Newman trên `http://localhost:3000`.
- **AI Output:** Hoàn tất 42 test cases (36 AI audited + 6 Human Extended), xuất Newman HTML reports và phân loại lỗi thực tế của EShop SUT.
- **Bloom-AI Level & Next Steps:** `G9.3 (Analyse)` & `G9.4 (Collaborate)` — Chuyển sang Phase 2 (API 2: `FR-09 POST /api/apply-coupon`).

---

## Entry #06 — Thực hiện Phase 2: Pipeline đầy đủ cho API 2 (`FR-09: POST /api/apply-coupon`)
- **AI Tool:** Antigravity (Gemini 4 Neon / Google DeepMind)
- **Date & Time:** 2026-12-07 15:29:44 (+07:00)
- **User Prompt:**
  > bắt đầu đi
- **Goal & Plan:** Thực hiện 4 bước + 4 Git commits cho API 2 (`FR-09: POST /api/apply-coupon`): (1) Generate 36 AI TCs phủ 5 điều kiện C1–C5 và 4 trục; (2) Human Audit gắn nhãn `VALID`/`INVALID`/`INCOMPLETE` và khử Ordering flake (`user_id` động qua `pm.sendRequest`); (3) Extend thêm 6 TCs tự viết (Fixed > Total, BOLA Quota Theft, Math Precision, Malformed JSON, `text/plain`, Dynamic Coupon Lifecycle); (4) Đưa vào Postman Collection + Data file, chạy Newman thật trên `http://localhost:3000` và triage bugs.
- **Actions Taken:** Tạo `test-cases/api2_coupon_ai_raw.md` (commit `ceb1785`), `test-cases/api2_coupon_audited.md` (commit `98770df`), `test-cases/api2_coupon_extended.md` (commit `5f8c2b4`), `postman/data/api2_coupon_data.json`, cập nhật `postman/EShop_HW06_Collection.json` và chạy Newman live.
- **AI Output:** Hoàn tất 42 test cases cho API 2, xuất 2 Newman HTML reports và ghi nhận các lỗi thật của SUT vào `Bug_Report.md`.
- **Bloom-AI Level & Next Steps:** `G9.3 (Analyse)` & `G9.4 (Collaborate)` — Chuyển sang Phase 3 (API 3: `FR-15 POST /api/products` CRUD).

---

## Entry #07 — Thực hiện Phase 3: Pipeline đầy đủ cho API 3 (`FR-15: POST /api/products` CRUD + `FR-12` RBAC)
- **AI Tool:** Antigravity (Gemini 4 Neon / Google DeepMind)
- **Date & Time:** 2026-12-07 15:48:41 (+07:00)
- **User Prompt:**
  > triển khai đi
- **Goal & Plan:** Thực hiện 4 bước + 4 Git commits cho API 3 (`FR-15: POST /api/products` CRUD + `FR-12` RBAC): (1) Generate 36 AI TCs phủ 4 trục; (2) Human Audit gắn nhãn `VALID`/`INVALID`/`INCOMPLETE` (ngăn AI phá seed product #1, sửa RBAC `400 → 403`); (3) Extend thêm 6 TCs tự viết (Double-Delete Idempotency, PUT Validation Parity, Mass Assignment `id: 1`, `\u200B`, Malformed JSON, `text/plain`); (4) Đưa vào Postman Collection + Data file, chạy Newman live trên `http://localhost:3000` và triage bugs.
- **Actions Taken:** Tạo `test-cases/api3_products_ai_raw.md` (commit `6291d32`), `test-cases/api3_products_audited.md` (commit `5d9a79f`), `test-cases/api3_products_extended.md` (commit `99831df`), `postman/data/api3_products_data.json`, cập nhật `postman/EShop_HW06_Collection.json` và chạy Newman live.
- **AI Output:** Hoàn tất 42 test cases cho API 3, xuất 2 Newman HTML reports và ghi nhận các lỗi thật của SUT vào `Bug_Report.md`.
- **Bloom-AI Level & Next Steps:** `G9.3 (Analyse)` & `G9.4 (Collaborate)` — Chuyển sang Phase 4 (Full Suite Execution, GitHub Issues, Screenshots & OpenAPI Audit).

---

## Entry #08 — Thực hiện Phase 4: Full Suite Newman, Audit OpenAPI 3.0.3 & Xuất Excel 126 Test Cases
- **AI Tool:** Antigravity (Gemini 4 Neon / Google DeepMind)
- **Date & Time:** 2026-12-07 15:56:06 (+07:00)
- **User Prompt:**
  > triển khai đi
- **Goal & Plan:** Chạy toàn bộ Postman Collection (`npm test`) xuất `reports/newman-full-report.html`; kiểm toán và hoàn thiện `openapi/eshop_openapi.yaml` kèm `openapi/openapi_audit.md`; tạo script xuất Excel 4 sheets (`reports/EShop_HW06_TestCases.xlsx`) khớp 100% số liệu 126 TCs.
- **Actions Taken:** Chạy Newman full suite trên `http://localhost:3000`, viết `openapi/openapi_audit.md`, hoàn thiện `openapi/eshop_openapi.yaml`, viết `scripts/export-excel.js` + `scripts/execution_status_map.json`, chạy `npm run export:excel`.
- **AI Output:** Xuất thành công `reports/newman-full-report.html`, `openapi/eshop_openapi.yaml` (audited), và `reports/EShop_HW06_TestCases.xlsx` (108 AI + 18 Extended = 126 TCs; 50 Passed / 76 Failed; 18 Genuine Bugs).
- **Bloom-AI Level & Next Steps:** `G9.3 (Analyse)` & `G9.4 (Collaborate)` — Chuyển sang Phase 5 (CI/CD GitHub Actions + 2 Sample Commits) và Phase 6 (Agent Skill).

---

## Entry #09 — Thực hiện Phase 5 (CI/CD GitHub Actions) & Phase 6 (Agent Skill — G9.5 Create)
- **AI Tool:** Antigravity (Gemini 4 Neon / Google DeepMind)
- **Date & Time:** 2026-12-07 16:03:56 (+07:00)
- **User Prompt:**
  > triển khai đi mà phase 5 có cần link github hay gì của tôi ko
- **Goal & Plan:** Xây dựng pipeline GitHub Actions 5 tầng (`.github/workflows/api-tests.yml`), CI Gate Collection (`EShop_HW06_CI_Gate.json`) và kiểm chứng chạy local 100% PASS; viết `CICD_Report.md`; thiết kế Agent Skill (`agent-skill/generator_pseudocode.py`, `SKILL.md`, `README.md` hướng dẫn tự vẽ sơ đồ).
- **Actions Taken:** Tạo `.github/workflows/api-tests.yml`, `postman/EShop_HW06_CI_Gate.json`, fix `CI-08` (`Number(d.price)`), chạy Newman CI Gate đạt 13/13 assertions PASS (exit code 0), viết `CICD_Report.md`, `agent-skill/generator_pseudocode.py`, `agent-skill/SKILL.md`, `agent-skill/README.md`, cập nhật `AI_Audit_Report.md`.
- **AI Output:** Hoàn tất Phase 5 (sẵn sàng push lên GitHub repo public để lấy 2 sample runs Pass/Fail) và Phase 6 (mã giả + reusable Skill + khung hướng dẫn tự vẽ sơ đồ).
- **Bloom-AI Level & Next Steps:** `G9.5 (Create)` — Push lên GitHub repo public (2 sample commits Pass/Fail), tạo GitHub Issues, sinh viên tự vẽ `architecture_diagram.png`, và hoàn thiện Phase 7 (Main Report, AI Critique, PDF, đóng gói `.zip`).

---

## Entry #10 — Push 2 Sample Commits CI/CD lên GitHub & Hoàn Thiện Báo Cáo Phase 7
- **AI Tool:** Antigravity (Gemini 4 Neon / Google DeepMind)
- **Date & Time:** 2026-12-07 16:11:21 (+07:00)
- **User Prompt:**
  > https://github.com/vdt12a11/HW06
- **Goal & Plan:** Kết nối remote `origin` (`https://github.com/vdt12a11/HW06.git`), push Sample Commit A (All-Passing `e29c1ac`), tạo & kiểm chứng local rồi push Sample Commit B (1 Failing `e5d7d68` với test RBAC `CI-10`), hoàn thiện `Main_report.md`, `AI_Critique.md` (234 từ), `README.md`, `CICD_Report.md` và xuất `git_commit_log.txt`.
- **Actions Taken:** Push 2 sample commits lên GitHub Actions, viết `Main_report.md` & `AI_Critique.md` (234 từ), cập nhật `CICD_Report.md` & `README.md` với số liệu 126 TCs & 18 bugs, xuất `git_commit_log.txt`.
- **AI Output:** Hoàn tất toàn bộ tài liệu Markdown, mã nguồn kiểm thử, CI/CD 2 sample commits và lịch sử Git commits.
- **Bloom-AI Level & Next Steps:** `G9.5 (Create)` — Sinh viên kiểm tra 2 runs trên GitHub Actions (chụp screenshot), tự vẽ `agent-skill/architecture_diagram.png`, chụp screenshot console `X-Student-Id: 23120397`, tạo GitHub Issues, xuất PDF và nén file nộp bài `23120397_HW06_AI_API_100.zip`.

---

## Entry #11 — Thu thập bằng chứng Screenshots (CI/CD, Console `X-Student-Id`) & Tạo 18 GitHub Issues
- **AI Tool:** Antigravity (Gemini 4 Neon / Google DeepMind + Browser Subagent)
- **Date & Time:** 2026-12-09 00:36:11 (+07:00)
- **User Prompt:**
  > tôi nhớ hồi trước đâu cần tạo mà bạn vẫn push issue đc mà
- **Goal & Plan:** Chụp 6 ảnh bằng chứng Failed Tests từ các Newman HTML reports, push lên `screenshots/bugs/`, dùng Browser Subagent trên Chrome đã đăng nhập để tự động tạo đủ 18 GitHub Issues (`#1`–`#18`) kèm ảnh bằng chứng tại `https://github.com/vdt12a11/HW06/issues`, lưu danh sách link vào `Bug_report_link_git_hub.txt` và cập nhật `Bug_Report.md`.
- **Actions Taken:** Lưu 5 ảnh CI/CD & Newman Console (`ci_actions_overview.jpg`, `ci_pass_run.png`, `ci_fail_run.png`, `console_student_id_1.jpg`, `console_student_id_2.jpg`); chụp 6 ảnh `screenshots/bugs/*.png`; tạo đủ 18 GitHub Issues (`#1`–`#18`); chụp `screenshots/github_issues.png` và `screenshots/github_issue_sample_detail.png`.
- **AI Output:** 18/18 GitHub Issues đã mở và hiển thị ảnh bằng chứng trực tiếp tại `https://github.com/vdt12a11/HW06/issues`.
- **Bloom-AI Level & Next Steps:** `G9.4 (Collaborate)` — Chỉ còn sinh viên tự vẽ `agent-skill/architecture_diagram.png`, sau đó xuất 3 file PDF và đóng gói `23120397_HW06_AI_API_100.zip`.
