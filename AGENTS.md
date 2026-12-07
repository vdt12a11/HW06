# Quy định và Hướng dẫn dành cho AI Agent (HW06 - API Testing)

Tài liệu này định nghĩa các quy tắc bắt buộc mà AI Agent phải tuân thủ trong suốt quá trình đồng hành cùng sinh viên (**VĂN ĐỨC TUẤN — MSSV: `23120397`**) thực hiện bài tập **HW06 – API Testing** trên hệ thống **EShop SUT**.

---

## 📌 1. PHẠM VI 3 API ĐÃ CHỐT (KHÔNG TRÙNG LẶP TRONG NHÓM)

| Pool | Feature | Endpoint chính (và vòng đời kiểm chứng) |
| :---: | :--- | :--- |
| **Pool A** | **FR-01: Account Registration** | `POST /api/register` *(kèm kiểm chứng side-effect qua `POST /api/login`)* |
| **Pool B** | **FR-09: Discount Coupons** | `POST /api/apply-coupon` *(kèm kiểm chứng Auth JWT, BOLA `user_id`, trạng thái lượt dùng & công thức tính tiền)* |
| **Pool C** | **FR-15: Admin Product Management (CRUD)** | `POST /api/products` *(kèm vòng đời State Transition `GET / PUT / DELETE /api/products/:id` & RBAC `FR-12`)* |

---

## 📌 2. QUY TẮC BẮT BUỘC: GHI PROMPT LOG & AI AUDIT REPORT

Theo mục **2 (Guiding Principles)**, mục **9 (AI Audit Report)** của đề bài HW06 và biểu mẫu quy chuẩn `[AI-02] - FIT@HCMUS`:

### A. Ghi Prompt Log sau MỖI LẦN PROMPT vào [`Prompt_log.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/Prompt_log.md)
Mỗi tương tác prompt của người dùng phải được lưu ngay lập tức (**append, tuyệt đối không ghi đè**) theo cấu trúc:
- **AI Tool:** Antigravity (Gemini 4 Neon / Google DeepMind)
- **Date & Time:** Timestamp thực tế (ISO / giờ địa phương)
- **User Prompt:** Nguyên văn prompt.
- **Goal & Plan:** Mục tiêu và kế hoạch xử lý.
- **Actions Taken:** Các công cụ, file và lệnh đã chạy.
- **AI Output:** Tóm tắt kết quả trả về.
- **Bloom-AI Level & Next Steps:** Đánh giá cấp độ Bloom-AI (`G9.2 Apply`, `G9.3 Analyse`, `G9.4 Collaborate`, `G9.5 Create`) và bước tiếp theo.

### B. TỰ ĐỘNG GHI / CẬP NHẬT VÀO [`AI_Audit_Report.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/AI_Audit_Report.md) KHI CÓ ARTIFACT KIỂM THỬ THỰC TẾ
Chỉ những **sản phẩm kiểm thử cụ thể (Test Artifacts)** mới được ghi vào Bảng Kiểm toán 5 cột chuẩn FIT@HCMUS:
- Bộ test cases do AI sinh từng bước ($\ge 35$ TCs / API) cho API 1, API 2, API 3.
- Kết quả **Human Review & Audit** (gắn nhãn `VALID` / `INVALID` / `INCOMPLETE` + lý do + bản sửa).
- Bộ **Extended Test Cases** ($\ge 5$ TCs tự viết / API) bổ sung các ca AI bỏ sót (Security, State Transitions, Idempotency, Error Contract) + phân tích nguyên nhân AI bỏ sót.
- Postman Collection (`.json`), Environment, Data-driven files (`.json`/`.csv`), Pre-request & Test Scripts (6 tầng assertion).
- File OpenAPI Specification (`openapi/eshop_openapi.yaml`) (nếu sinh bằng AI phải qua Audit).
- Cấu hình CI/CD GitHub Actions (`.github/workflows/api-tests.yml`) & báo cáo 2 sample commits (Pass / Fail).
- Báo cáo lỗi SUT (`Bug_Report.md` & GitHub Issues kèm screenshot).
- Thiết kế **Agent Skill** (AI-driven API Test Generator — pseudocode & `SKILL.md`; sơ đồ do sinh viên tự vẽ).

*(Lưu ý: Các thao tác đọc đề bài, thiết lập thư mục, `npm install`, `git init` KHÔNG ghi vào Bảng Kiểm toán Test Artifact).*

Định dạng bảng 5 cột bắt buộc trong [`AI_Audit_Report.md`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/AI_Audit_Report.md):
```markdown
| (1) Prompt + Công cụ | (2) Output AI | (3) Verdict | (4) Lý do (ISTQB / OWASP API / API Testing Best Practices) | (5) Bản SV sửa (Human Review & Changes) |
```

---

## 📌 3. QUY TẮC QUẢN LÝ PHIÊN BẢN VỚI GIT COMMIT LOG (MỤC 12)

> *"Create a new Git commit for each step of the procedure (for example: generation, audit, extension, and execution for each API). Provide the Git commit log in a text-based file format."*

- **Mỗi bước kỹ thuật của từng API là 1 Git Commit riêng biệt:**
  - `feat(api1): generate AI test cases for FR-01 POST /api/register`
  - `docs(api1): audit and refine AI test cases (VALID/INVALID/INCOMPLETE)`
  - `feat(api1): extend FR-01 with human-authored security and edge test cases`
  - `test(api1): implement Postman collection, data file, and execute Newman run`
  - *(Lặp lại tương tự cho `api2` và `api3`, cộng thêm các commit cho `openapi`, `ci`, `agent-skill`, `reports`)*
- Xuất toàn bộ lịch sử ra `git_commit_log.txt` trước khi đóng gói nộp bài.

---

## 🎯 4. TIÊU CHUẨN KỸ THUẬT API TESTING (ĐỀ BÀI + SLIDE BÀI GIẢNG)

### 4.1. 4 Trục bao phủ bắt buộc cho mỗi API ($\ge 35$ AI TCs + $\ge 5$ Extended TCs)
1. **Domain Partitions (Equivalence Partitioning & BVA):** Kiểm tra mọi tham số (hợp lệ, biên min/max, vượt biên, thiếu trường bắt buộc, sai kiểu dữ liệu, null/empty/whitespace, unicode/ký tự đặc biệt).
2. **State Transitions:** Kiểm tra vòng đời trạng thái và Side-effects (VD: chưa đăng ký → đăng ký → đăng nhập được / từ chối trùng email; coupon hợp lệ → dùng đến `max_uses_per_user` → bị chặn / hết hạn; sản phẩm tạo → `GET` thấy → `PUT` chỉ đổi đúng sản phẩm đó → `DELETE` → `GET` trả `404`).
3. **Security (`SEC-01`–`SEC-07` ánh xạ OWASP API Security Top 10 2023):**
   - `API1:2023` BOLA / IDOR (truyền `user_id` của người khác ở `apply-coupon`).
   - `API2:2023` Broken Authentication (thiếu JWT / JWT sai / JWT hết hạn → `401`).
   - `API3:2023` Broken Object Property Level Auth / Mass Assignment (chèn `role: "admin"` khi đăng ký; giả mạo giá/tổng tiền).
   - `API5:2023` Broken Function Level Auth / RBAC (user thường gọi `POST/PUT/DELETE /api/products` → bắt buộc `403`).
   - `SEC-04` XSS Payload, `SEC-05` SQL Injection, `API7:2023` SSRF (`imageUrl`), `API8:2023` Error Stack-Trace Leakage.
4. **Schema Validation (Contract Testing):** Khẳng định JSON response khớp chính xác cấu trúc, tên trường và kiểu dữ liệu trong đặc tả (sử dụng `ajv` JSON Schema trong Postman Test Script).

### 4.2. 6 Tầng Assertion chuẩn (API Testing Slide 6 & 9)
Mỗi request trong Postman Test Script phải kiểm tra đầy đủ theo khả năng của endpoint:
1. **Status code** (`200/201/400/401/403/404/429/500`)
2. **Body values** (giá trị nghiệp vụ, công thức tính toán, thông báo lỗi)
3. **JSON Schema** (field names, types, required properties)
4. **Headers** (`Content-Type: application/json`; và Pre-request Script luôn chèn `X-Student-Id: 23120397`)
5. **Latency (NFR Performance)** (`pm.response.responseTime < 2000` ms)
6. **Side-effects** (đọc lại DB/API sau thao tác ghi để chứng minh trạng thái đã đổi đúng)

### 4.3. Quy tắc Anti-AI-Cheat (Mục 11 — TUYỆT ĐỐI TUÂN THỦ)
1. **Header `X-Student-Id: 23120397`:** Được tiêm tự động qua Collection Pre-request Script trên mọi request và in ra console (`console.log(...)`) để chụp ảnh màn hình làm bằng chứng.
2. **Newman Execution Output:** Chạy thật trên EShop local (`localhost:3000` / `127.0.0.1:3000`), không chỉnh sửa hay bịa đặt kết quả HTML report.
3. **Sơ đồ kiến trúc Agent Skill (Mục 7):** **Sinh viên tự vẽ** (Draw.io / Excalidraw / ...); AI chỉ hỗ trợ thiết kế luồng và viết pseudocode, tuyệt đối không dùng AI sinh ảnh sơ đồ nộp thay.

---

## 🔍 5. QUY TRÌNH REVIEW KẾT QUẢ & EXECUTION TRIAGE

### 5.1. Checklist Review Test Case AI sinh (Audit)
Gắn nhãn từng TC là `VALID`, `INVALID`, hoặc `INCOMPLETE` dựa trên:
- Khớp đặc tả `eshop-sut/README.md` và `api_specification.md` (tránh AI bịa endpoint/field không có thật).
- Dự đoán HTTP Status Code & Expected Response hợp lý (không lẫn lộn `400`, `401`, `403`, `404`, `409`).
- Bao phủ đủ giá trị biên (BVA) và kết hợp điều kiện (ví dụ 5 điều kiện C1–C5 của FR-09).
- Độc lập dữ liệu (Test Isolation: dùng email/tên duy nhất bằng timestamp/biến động khi tạo mới để không gây flaky theo thứ tự chạy — `Ordering` flake).

### 5.2. Execution Result Triage (Script Defect vs. Genuine SUT Bug)
Khi Newman báo **FAILED**, phân loại vào 1 trong 2 nhóm:
- **Nhóm A — Lỗi kịch bản / Collection (Script Defect / False Negative):** SUT hoạt động đúng đặc tả, nhưng test script sai URL, sai schema, quên lưu token, hoặc đụng độ dữ liệu (`Ordering` / `Timing` / `Environment` flake theo Seminar T07 Slide 14) → **Sửa lại Collection/Data file**, ghi nhận vào cột `(5)` trong `AI_Audit_Report.md`.
- **Nhóm B — Lỗi thật của hệ thống EShop (Genuine SUT Bug / True Positive):** Test script khẳng định đúng đặc tả (`README.md`), nhưng backend EShop xử lý sai (ví dụ: không kiểm tra mật khẩu mạnh, không kiểm tra `role = 'admin'`, cho phép `user_id` của người khác dùng coupon, cho phép `price <= 0`, lộ mật khẩu/stack trace...) → **TUYỆT ĐỐI KHÔNG sửa assertion để ép PASS!** Giữ nguyên assertion đúng đặc tả, chụp bằng chứng và lập **Bug Report** (`Bug_Report.md` + **GitHub Issues**).
