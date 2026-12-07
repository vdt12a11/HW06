# Bug Report — HW06 API Testing (EShop SUT)

- **Sinh viên:** VĂN ĐỨC TUẤN (`23120397`)
- **SUT:** EShop Backend API (`http://localhost:3000` — `https://github.com/ttbhanh/eshop-sut`)
- **Nguyên tắc Triage:** Toàn bộ lỗi dưới đây là **Genuine SUT Bugs (True Positives)** được xác nhận qua thực thi thật bằng Postman/Newman; mọi assertion đều giữ đúng theo đặc tả `eshop-sut/README.md` và `api_specification.md`.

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
- **GitHub Issue:** *(Sẽ cập nhật link sau khi đẩy lên GitHub Issues ở Phase 4)*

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
