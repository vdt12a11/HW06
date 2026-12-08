# Bug Report — HW06 API Testing (EShop SUT)

- **Sinh viên:** VĂN ĐỨC TUẤN (`23120397`)
- **SUT:** EShop Backend API (`http://localhost:3000` — `https://github.com/ttbhanh/eshop-sut`)
- **Nguyên tắc Triage:** Toàn bộ lỗi dưới đây là **Genuine SUT Bugs (True Positives)** được xác nhận qua thực thi thật bằng Postman/Newman; mọi assertion đều giữ đúng theo đặc tả `eshop-sut/README.md` và `api_specification.md`.
- **GitHub Issues (18 Issues kèm ảnh bằng chứng):** `https://github.com/vdt12a11/HW06/issues` (chi tiết xem [`Bug_report_link_git_hub.txt`](Bug_report_link_git_hub.txt) và ảnh chụp [`screenshots/github_issues.png`](screenshots/github_issues.png))

### Bảng Tra Cứu Nhanh 18 GitHub Issues

| Bug ID | API | Severity | GitHub Issue Link | Ảnh bằng chứng |
| :--- | :---: | :---: | :--- | :--- |
| `BUG-API1-01` | API 1 | Critical | [#1](https://github.com/vdt12a11/HW06/issues/1) | `screenshots/bugs/api1_dd_failed.png` |
| `BUG-API1-02` | API 1 | High | [#2](https://github.com/vdt12a11/HW06/issues/2) | `screenshots/bugs/api1_dd_failed.png` |
| `BUG-API1-03` | API 1 | Critical | [#3](https://github.com/vdt12a11/HW06/issues/3) | `screenshots/bugs/api1_state_failed.png` |
| `BUG-API1-04` | API 1 | Medium | [#4](https://github.com/vdt12a11/HW06/issues/4) | `screenshots/bugs/api1_state_failed.png` |
| `BUG-API1-05` | API 1 | Medium | [#5](https://github.com/vdt12a11/HW06/issues/5) | `screenshots/bugs/api1_state_failed.png` |
| `BUG-API2-01` | API 2 | Critical | [#6](https://github.com/vdt12a11/HW06/issues/6) | `screenshots/bugs/api2_dd_failed.png` |
| `BUG-API2-02` | API 2 | High | [#7](https://github.com/vdt12a11/HW06/issues/7) | `screenshots/bugs/api2_dd_failed.png` |
| `BUG-API2-03` | API 2 | Critical | [#8](https://github.com/vdt12a11/HW06/issues/8) | `screenshots/bugs/api2_dd_failed.png` |
| `BUG-API2-04` | API 2 | Critical | [#9](https://github.com/vdt12a11/HW06/issues/9) | `screenshots/bugs/api2_state_failed.png` |
| `BUG-API2-05` | API 2 | Critical | [#10](https://github.com/vdt12a11/HW06/issues/10) | `screenshots/bugs/api2_state_failed.png` |
| `BUG-API2-06` | API 2 | High | [#11](https://github.com/vdt12a11/HW06/issues/11) | `screenshots/bugs/api2_state_failed.png` |
| `BUG-API2-07` | API 2 | Medium | [#12](https://github.com/vdt12a11/HW06/issues/12) | `screenshots/bugs/api2_state_failed.png` |
| `BUG-API3-01` | API 3 | Critical | [#13](https://github.com/vdt12a11/HW06/issues/13) | `screenshots/bugs/api3_state_failed.png` |
| `BUG-API3-02` | API 3 | Critical | [#14](https://github.com/vdt12a11/HW06/issues/14) | `screenshots/bugs/api3_dd_failed.png` |
| `BUG-API3-03` | API 3 | High | [#15](https://github.com/vdt12a11/HW06/issues/15) | `screenshots/bugs/api3_dd_failed.png` |
| `BUG-API3-04` | API 3 | High | [#16](https://github.com/vdt12a11/HW06/issues/16) | `screenshots/bugs/api3_state_failed.png` |
| `BUG-API3-05` | API 3 | Medium | [#17](https://github.com/vdt12a11/HW06/issues/17) | `screenshots/bugs/api3_state_failed.png` |
| `BUG-API3-06` | API 3 | Medium | [#18](https://github.com/vdt12a11/HW06/issues/18) | `screenshots/bugs/api3_state_failed.png` |

---

## API 1 — `FR-01: POST /api/register` (5 Genuine Bugs)

### `BUG-API1-01` — Thiếu kiểm tra dữ liệu đầu vào (`name`, `email`, `password`) trên `POST /api/register`
- **Severity:** Critical | **Priority:** P1 | **Loại lỗi:** Functional / Domain Validation (`FR-01`)
- **Test Cases phát hiện:** `API1-TC04`–`TC06`, `TC08`–`TC12`, `TC14`–`TC18`, `TC23`, `TC24`, `TC26`, `TC29`–`TC31`, `TC33`, `TC35`, `API1-EXT-05`
- **Các bước tái hiện (Steps to Reproduce):**
  1. Gửi `POST http://localhost:3000/api/register` với header `Content-Type: application/json`, `X-Student-Id: 23120397`.
  2. Thử bất kỳ payload sai đặc tả nào: `{"name":"","email":"bad","password":"123"}`, `{}` (body rỗng), `{"name":"   ",...}`, `{"name":"\u200B\u200B\u200B",...}`, hoặc `password: "Abcde1!"` (7 ký tự).
- **Expected Result (`FR-01`):** Trả về HTTP `400 Bad Request` kèm thông báo lỗi JSON hợp lệ và không tạo tài khoản trong CSDL.
- **Actual Result:** Backend trả về **`200 OK`** (`{"message":"User registered successfully","id":...}`) và tạo thật tài khoản trong CSDL (kiểm chứng ở `API1-TC23`: tài khoản với mật khẩu `"123"` đăng nhập thành công ngay sau đó với `200 OK`).
- **GitHub Issue:** [#1](https://github.com/vdt12a11/HW06/issues/1)

### `BUG-API1-02` — Cho phép đăng ký trùng Email (kể cả Email Admin & biến thể hoa/thường/khoảng trắng)
- **Severity:** High | **Priority:** P1 | **Loại lỗi:** State Transition / Uniqueness (`FR-01`)
- **Test Cases phát hiện:** `API1-TC19`, `API1-TC20`, `API1-TC21`, `API1-EXT-03`
- **Các bước tái hiện:**
  1. Gửi `POST http://localhost:3000/api/register` với `email: "test@eshop.com"` hoặc `"admin@eshop.com"` hoặc `"TEST@ESHOP.COM"` hoặc đăng ký 2 lần liên tiếp cùng email có khoảng trắng + viết hoa.
- **Expected Result (`FR-01`):** Từ chối đăng ký với HTTP `400 Bad Request` hoặc `409 Conflict` vì email đã tồn tại.
- **Actual Result:** Backend trả về **`200 OK`** và tạo bản ghi trùng lặp.

### `BUG-API1-03` — Lộ trường `password` trong phản hồi `GET /api/users/me` sau khi đăng ký *(AI bỏ sót — phát hiện bởi Human Extended `API1-EXT-06`)*
- **Severity:** Critical | **Priority:** P1 | **Loại lỗi:** Security (`SEC-01` / `OWASP API3:2023 Excessive Data Exposure`)
- **Test Cases phát hiện:** `API1-EXT-06`
- **Các bước tái hiện:**
  1. Đăng ký tài khoản mới qua `POST /api/register`.
  2. Đăng nhập qua `POST /api/login` để lấy JWT token.
  3. Gọi `GET http://localhost:3000/api/users/me` với header `Authorization: Bearer <token>`.
- **Expected Result (`SEC-01`):** Hồ sơ người dùng trả về khớp `name`, `email`, `role = "user"` và **tuyệt đối không chứa trường `password`**.
- **Actual Result:** Phản hồi `200 OK` của `GET /api/users/me` trả về trực tiếp thuộc tính `password` trong JSON object (`expected { id: 7837, ...(9) } to not have property 'password'`).

### `BUG-API1-04` — Rò rỉ Stack Trace HTML (`node_modules`) khi gửi JSON sai cú pháp *(AI bỏ sót — phát hiện bởi Human Extended `API1-EXT-02`)*
- **Severity:** Medium | **Priority:** P2 | **Loại lỗi:** Security (`OWASP API8:2023 Security Misconfiguration`) & NFR 8 (Error Handling)
- **Test Cases phát hiện:** `API1-EXT-02`
- **Các bước tái hiện:**
  1. Gửi `POST http://localhost:3000/api/register` với `Content-Type: application/json` và raw body lỗi cú pháp: `{"name": "Broken", "email": `.
- **Expected Result:** Trả về JSON error chuẩn hóa (`400 Bad Request`), không chứa HTML stack trace hay đường dẫn nội bộ `node_modules`.
- **Actual Result:** Express trả về trang lỗi HTML mặc định (`<!DOCTYPE html>...`) lộ đường dẫn nội bộ `node_modules` trong stack trace.

### `BUG-API1-05` — Server sập `500 Internal Server Error` khi nhận `Content-Type: text/plain` *(AI bỏ sót — phát hiện bởi Human Extended `API1-EXT-04`)*
- **Severity:** Medium | **Priority:** P2 | **Loại lỗi:** Protocol / Error Handling (NFR 8)
- **Test Cases phát hiện:** `API1-EXT-04`
- **Các bước tái hiện:**
  1. Gửi `POST http://localhost:3000/api/register` với header `Content-Type: text/plain` và raw body JSON string.
- **Expected Result:** Trả về `400 Bad Request` hoặc `415 Unsupported Media Type`, tuyệt đối không crash `500`.
- **Actual Result:** Backend trả về **`500 Internal Server Error`** do không xử lý trường hợp `req.body` là `undefined`.

---

## API 2 — `FR-09: POST /api/apply-coupon` (7 Genuine Bugs)

### `BUG-API2-01` — Sai công thức tính giảm giá theo phần trăm (`percent`), trả về `discount_amount` âm hàng triệu đồng
- **Severity:** Critical | **Priority:** P1 | **Loại lỗi:** Business Logic / Calculation (`FR-09`)
- **Test Cases phát hiện:** `API2-TC01`, `TC06`, `TC18`, `TC20`, `TC22`, `TC30`, `TC32`, `TC34`, `API2-EXT-03`, `API2-EXT-06`
- **Các bước tái hiện:**
  1. Gửi `POST http://localhost:3000/api/apply-coupon` với `{"code":"SAVE10","total_amount":500000,"user_id":<id>}` (mã `SAVE10` giảm 10%).
- **Expected Result (`FR-09`):** `discount_amount = 50000`, `final_amount = 450000`.
- **Actual Result:** Backend trả về **`discount_amount = -4500000`** (và với mã 20% trên đơn `200,000₫` ở `API2-EXT-06`, trả về **`-3800000`**).

### `BUG-API2-02` — Lỗi biên Off-by-one ở điều kiện C3 (`min_order_amount`: dùng `>` thay vì `>=`)
- **Severity:** High | **Priority:** P1 | **Loại lỗi:** Boundary Logic (`FR-09` Condition C3)
- **Test Cases phát hiện:** `API2-TC04` (`SAVE10` tại `300,000₫`), `API2-TC07` (`BIGBUY` tại `500,000₫`)
- **Các bước tái hiện:**
  1. Gửi `POST /api/apply-coupon` với `code: "SAVE10"`, `total_amount: 300000` (hoặc `code: "BIGBUY"`, `total_amount: 500000`).
- **Expected Result (`FR-09` C3):** Tổng đơn hàng **`>=`** `min_order_amount` phải hợp lệ (`200 OK`).
- **Actual Result:** Backend từ chối với **`400 Bad Request`**.

### `BUG-API2-03` — Thiếu kiểm tra xác thực JWT trên `POST /api/apply-coupon` (vi phạm C4 / `SEC-02`)
- **Severity:** Critical | **Priority:** P1 | **Loại lỗi:** Security (`SEC-02` / `OWASP API2:2023 Broken Authentication`)
- **Test Cases phát hiện:** `API2-TC24` (không gửi `Authorization`), `API2-TC25` (`Bearer invalid.jwt.signature`)
- **Expected Result (`FR-09` C4 & `SEC-02`):** Bắt buộc trả về **`401 Unauthorized`**.
- **Actual Result:** Backend vẫn xử lý thành công và trả về **`200 OK`** dù không có JWT hoặc JWT giả mạo.

### `BUG-API2-04` — Không kiểm soát giới hạn số lần dùng mỗi người (`max_uses_per_user` — vi phạm C5)
- **Severity:** Critical | **Priority:** P1 | **Loại lỗi:** State Transition / Quota (`FR-09` Condition C5)
- **Test Cases phát hiện:** `API2-TC20` (`SAVE10` dùng lần 2), `API2-TC21` (`VIP100` dùng lần 3)
- **Expected Result (`FR-09` C5):** Từ chối với **`400 Bad Request`** khi số lần dùng đạt ngưỡng `max_uses_per_user`.
- **Actual Result:** Backend tiếp tục trả về **`200 OK`** không giới hạn số lần áp dụng.

### `BUG-API2-05` — Lỗ hổng BOLA / IDOR cho phép mạo danh `user_id` của người dùng khác
- **Severity:** Critical | **Priority:** P1 | **Loại lỗi:** Security (`OWASP API1:2023 BOLA`)
- **Test Cases phát hiện:** `API2-TC26` (User A gửi `user_id: 1`), `API2-EXT-02` (User A gửi `user_id` của User C)
- **Expected Result:** Từ chối **`403 Forbidden`** khi `user_id` trong body khác tài khoản đang đăng nhập trong JWT.
- **Actual Result:** Backend chấp nhận và trả về **`200 OK`**.

### `BUG-API2-06` — `final_amount` bị âm (`-400,000₫`) khi mã `fixed` vượt quá tổng đơn hàng *(AI bỏ sót — phát hiện bởi Human Extended `API2-EXT-01`)*
- **Severity:** High | **Priority:** P2 | **Loại lỗi:** Business Logic / Financial Integrity
- **Test Cases phát hiện:** `API2-EXT-01`
- **Các bước tái hiện:** Admin tạo mã `fixed` giá trị `500,000₫` (`min_order_amount = 0`), User áp dụng vào đơn `total_amount = 100,000₫`.
- **Expected Result:** `final_amount` phải được chặn sàn `>= 0`.
- **Actual Result:** Backend trả về **`final_amount = -400000`**.

### `BUG-API2-07` — Lộ Stack Trace HTML (`node_modules`) khi JSON lỗi cú pháp & Crash `500` với `Content-Type: text/plain` *(AI bỏ sót — phát hiện bởi `API2-EXT-04`, `API2-EXT-05`)*
- **Severity:** Medium | **Priority:** P2 | **Loại lỗi:** Security (`OWASP API8:2023`) & NFR 8 (Error Handling)
- **Test Cases phát hiện:** `API2-EXT-04`, `API2-EXT-05`
- **Expected Result:** JSON error chuẩn `400`/`415`, không lộ `node_modules`, không crash `500`.
- **Actual Result:** Trả trang HTML chứa `node_modules` (`EXT-04`) và crash **`500 Internal Server Error`** (`EXT-05`).

---

## API 3 — `FR-15: POST /api/products` CRUD & `FR-12` RBAC (6 Genuine Bugs)

### `BUG-API3-01` — Thiếu hoàn toàn xác thực JWT và kiểm soát quyền Admin (`RBAC`) trên CRUD `/api/products`
- **Severity:** Critical | **Priority:** P1 | **Loại lỗi:** Security (`FR-12`, `SEC-02`, `SEC-03`, `OWASP API2:2023 & API5:2023 BFLA`)
- **Test Cases phát hiện:** `API3-TC24` (không JWT), `API3-TC25` (JWT giả), `API3-TC26` (user thường `POST`), `API3-TC27` (user thường `PUT`), `API3-TC28` (user thường `DELETE`)
- **Expected Result (`FR-12`, `SEC-02`, `SEC-03`):** Thiếu/sai JWT trả **`401 Unauthorized`**; user thường (`role = 'user'`) gọi `POST/PUT/DELETE` trả **`403 Forbidden`**.
- **Actual Result:** Backend trả **`200 OK`** cho phép người chưa đăng nhập hoặc tài khoản `user` thường tự do thêm, sửa, xóa sản phẩm của hệ thống!

### `BUG-API3-02` — Thiếu kiểm tra dữ liệu đầu vào (`name`, `price > 0`, `category_id`) trên cả `POST` và `PUT /api/products`
- **Severity:** Critical | **Priority:** P1 | **Loại lỗi:** Functional / Domain Validation (`FR-15`)
- **Test Cases phát hiện:** `API3-TC05`–`TC08`, `TC10`–`TC14`, `TC16`–`TC17`, `TC35`, `API3-EXT-02` *(PUT Validation Parity)*, `API3-EXT-04` (`\u200B`)
- **Expected Result (`FR-15`):** Từ chối **`400 Bad Request`** với `name` rỗng/khoảng trắng/`\u200B`/256 ký tự, `price <= 0`/chuỗi/`null`, `category_id` không tồn tại hoặc thiếu trên cả `POST` lẫn `PUT`.
- **Actual Result:** Cả `POST` lẫn `PUT` đều trả **`200 OK`** và ghi dữ liệu sai vào CSDL.

### `BUG-API3-03` — Chấp nhận lưu trực tiếp Stored XSS (`<script>`) và URI nguy hiểm (`javascript:alert(1)`)
- **Severity:** High | **Priority:** P1 | **Loại lỗi:** Security (`SEC-04` XSS & `OWASP API7:2023`)
- **Test Cases phát hiện:** `API3-TC30`, `API3-TC31`
- **Expected Result:** Từ chối `400 Bad Request` (hoặc lọc bỏ HTML/script & chặn scheme `javascript:`).
- **Actual Result:** Backend lưu trực tiếp payload độc hại và trả **`200 OK`**.

### `BUG-API3-04` — Trả sai `200 OK` thay vì `404 Not Found` khi `GET`/`PUT`/`DELETE` sản phẩm không tồn tại hoặc đã xóa *(gồm Double-Delete Idempotency `API3-EXT-01`)*
- **Severity:** High | **Priority:** P2 | **Loại lỗi:** State Transition / REST Error Semantics & Idempotency (Slide 19)
- **Test Cases phát hiện:** `API3-TC21` (`GET` sau khi xóa), `API3-TC22` (`PUT 999999`), `API3-TC23` (`DELETE 999999`), `API3-EXT-01` *(Double-Delete)*
- **Expected Result:** Trả về **`404 Not Found`** khi tài nguyên không tồn tại hoặc đã bị xóa.
- **Actual Result:** Backend trả **`200 OK`** cho cả sản phẩm không tồn tại lẫn xóa lặp 2 lần.

### `BUG-API3-05` — Lộ Stack Trace HTML (`node_modules`) khi gửi JSON sai cú pháp *(AI bỏ sót — phát hiện bởi `API3-EXT-05`)*
- **Severity:** Medium | **Priority:** P2 | **Loại lỗi:** Security (`OWASP API8:2023`) & NFR 8
- **Test Cases phát hiện:** `API3-EXT-05`
- **Expected Result:** Trả JSON error `400`, không lộ `node_modules`.
- **Actual Result:** Express trả trang HTML lộ stack trace chứa `node_modules`.

### `BUG-API3-06` — Server crash `500 Internal Server Error` khi nhận `Content-Type: text/plain` *(AI bỏ sót — phát hiện bởi `API3-EXT-06`)*
- **Severity:** Medium | **Priority:** P2 | **Loại lỗi:** Protocol / Error Handling (NFR 8)
- **Test Cases phát hiện:** `API3-EXT-06`
- **Expected Result:** Trả `400`/`415`, không crash `500`.
- **Actual Result:** Backend trả **`500 Internal Server Error`**.
