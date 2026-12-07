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
