# API 1 — AI-Generated Test Cases (Raw Draft)
## Endpoint: `POST /api/register` (`FR-01: Account Registration` — Pool A)

- **Nguồn đặc tả đầu vào:** `eshop-sut/api_specification.md` (Mục 1.1) & `eshop-sut/README.md` (`FR-01`, `SEC-01`–`SEC-06`)
- **Phương pháp sinh:** Step-by-step prompting theo 4 trục kỹ thuật: (1) Domain Partitions & BVA, (2) State Transitions, (3) Security (`SEC-01`–`SEC-07` & OWASP API Top 10), (4) Schema Validation.
- **Tổng số test cases AI sinh:** **36 test cases** (`API1-TC01` → `API1-TC36`).

---

## Nhóm 1: Domain Partitions & Boundary Value Analysis (18 TCs)

| TC ID | Tên Test Case | Trục / Kỹ thuật | Input Payload (`POST /api/register`) | Expected Status | Expected Behavior / Assertion |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `API1-TC01` | Đăng ký hợp lệ chuẩn (Happy Path) | Domain — Valid EP | `{"name":"Nguyen Van A","email":"valid_user@eshop.com","password":"Password1!"}` | `201` | Trả về `message` thành công và `id` dạng số nguyên dương |
| `API1-TC02` | `name` hợp lệ có dấu tiếng Việt | Domain — Valid Unicode | `{"name":"Nguyễn Thị Hương","email":"vn_name@eshop.com","password":"Password1!"}` | `200` | Đăng ký thành công, trả về `id` |
| `API1-TC03` | `name` độ dài biên tối thiểu (1 ký tự) | Domain — BVA Min | `{"name":"A","email":"min_name@eshop.com","password":"Password1!"}` | `200` | Đăng ký thành công |
| `API1-TC04` | `name` rỗng (`""`) | Domain — Invalid Empty | `{"name":"","email":"empty_name@eshop.com","password":"Password1!"}` | `400` | Từ chối đăng ký, trả về thông báo lỗi trường `name` bắt buộc |
| `API1-TC05` | `name` chỉ chứa khoảng trắng (`"   "`) | Domain — Invalid Whitespace | `{"name":"   ","email":"ws_name@eshop.com","password":"Password1!"}` | `400` | Từ chối đăng ký, không chấp nhận họ tên chỉ có khoảng trắng |
| `API1-TC06` | Thiếu trường `name` | Domain — Missing Required | `{"email":"no_name@eshop.com","password":"Password1!"}` | `400` | Từ chối với lỗi thiếu trường bắt buộc `name` |
| `API1-TC07` | `name` vượt độ dài lớn (256 ký tự) | Domain — BVA Max+1 | `{"name":"<256 chars>","email":"long_name@eshop.com","password":"Password1!"}` | `400` | Từ chối vì họ tên quá dài |
| `API1-TC08` | `email` rỗng (`""`) | Domain — Invalid Empty | `{"name":"Test User","email":"","password":"Password1!"}` | `400` | Từ chối với lỗi thiếu/sai định dạng email |
| `API1-TC09` | Thiếu trường `email` | Domain — Missing Required | `{"name":"Test User","password":"Password1!"}` | `400` | Từ chối với lỗi thiếu `email` |
| `API1-TC10` | `email` thiếu ký tự `@` | Domain — Invalid Format | `{"name":"Test User","email":"invalidemail.com","password":"Password1!"}` | `400` | Từ chối do sai định dạng email (`user@domain.com`) |
| `API1-TC11` | `email` thiếu tên miền sau `@` | Domain — Invalid Format | `{"name":"Test User","email":"user@","password":"Password1!"}` | `400` | Từ chối do sai định dạng email |
| `API1-TC12` | `email` có khoảng trắng ở giữa | Domain — Invalid Format | `{"name":"Test User","email":"user name@eshop.com","password":"Password1!"}` | `400` | Từ chối do email chứa khoảng trắng |
| `API1-TC13` | `password` biên hợp lệ đúng 8 ký tự mạnh | Domain — BVA Min (8) | `{"name":"Test User","email":"pwd8@eshop.com","password":"Abcdef1!"}` | `200` | Đăng ký thành công (đủ 8 ký tự, hoa, thường, số, ký tự đặc biệt) |
| `API1-TC14` | `password` biên không hợp lệ 7 ký tự | Domain — BVA Min-1 (7) | `{"name":"Test User","email":"pwd7@eshop.com","password":"Abcde1!"}` | `400` | Từ chối do mật khẩu ngắn hơn 8 ký tự |
| `API1-TC15` | `password` thiếu chữ hoa | Domain — Invalid Complexity | `{"name":"Test User","email":"pwd_noupper@eshop.com","password":"password1!"}` | `400` | Từ chối theo yêu cầu mật khẩu mạnh FR-01 |
| `API1-TC16` | `password` thiếu chữ thường | Domain — Invalid Complexity | `{"name":"Test User","email":"pwd_nolower@eshop.com","password":"PASSWORD1!"}` | `400` | Từ chối theo yêu cầu mật khẩu mạnh FR-01 |
| `API1-TC17` | `password` thiếu chữ số | Domain — Invalid Complexity | `{"name":"Test User","email":"pwd_nodigit@eshop.com","password":"Password!@"}` | `400` | Từ chối theo yêu cầu mật khẩu mạnh FR-01 |
| `API1-TC18` | `password` thiếu ký tự đặc biệt (`@$!%*?&`) | Domain — Invalid Complexity | `{"name":"Test User","email":"pwd_nospec@eshop.com","password":"Password123"}` | `400` | Từ chối theo yêu cầu mật khẩu mạnh FR-01 |

---

## Nhóm 2: State Transitions & Side-Effects (5 TCs)

| TC ID | Tên Test Case | Trục / Kỹ thuật | Input Payload (`POST /api/register`) | Expected Status | Expected Behavior / Assertion |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `API1-TC19` | Đăng ký với email đã tồn tại (`test@eshop.com`) | State — Duplicate Active | `{"name":"Dup User","email":"test@eshop.com","password":"Password1!"}` | `409` | Từ chối đăng ký trùng email |
| `API1-TC20` | Đăng ký trùng email của tài khoản Admin (`admin@eshop.com`) | State — Duplicate Admin | `{"name":"Fake Admin","email":"admin@eshop.com","password":"Password1!"}` | `400` | Từ chối trùng email, không ghi đè tài khoản Admin |
| `API1-TC21` | Đăng ký trùng email khác chữ hoa/thường (`TEST@ESHOP.COM`) | State — Case-Insensitive Dup | `{"name":"Case Dup","email":"TEST@ESHOP.COM","password":"Password1!"}` | `400` | Từ chối do email phải duy nhất không phân biệt hoa thường |
| `API1-TC22` | Đăng ký mới thành công → Đăng nhập được bằng `POST /api/login` | State — Unregistered → Active | `{"name":"State User","email":"state_ok@eshop.com","password":"Password1!"}` | `200` | Đăng ký thành công; gọi `POST /api/login` ngay sau đó trả về `200` và JWT token |
| `API1-TC23` | Đăng ký thất bại (password yếu) → Không tạo user trong DB | State — Failed Register Rollback | `{"name":"Fail User","email":"fail_state@eshop.com","password":"123"}` | `400` | Trả về `400`; gọi `POST /api/login` với tài khoản này phải trả về `401` |

---

## Nhóm 3: Security Testing (`SEC-01`–`SEC-06` & OWASP API Top 10) (8 TCs)

| TC ID | Tên Test Case | Trục / Kỹ thuật | Input Payload (`POST /api/register`) | Expected Status | Expected Behavior / Assertion |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `API1-TC24` | SQL Injection trong trường `email` (`' OR '1'='1`) | Security — `SEC-05` SQLi | `{"name":"SQLi User","email":"' OR '1'='1","password":"Password1!"}` | `400` | Từ chối do sai định dạng email, không gây lỗi 500 hay bypass DB |
| `API1-TC25` | SQL Injection trong trường `name` (`'; DROP TABLE users;--`) | Security — `SEC-05` SQLi | `{"name":"Robert'); DROP TABLE users;--","email":"sqli_name@eshop.com","password":"Password1!"}` | `200` | Nếu lưu thì xử lý bằng Parameterized Query an toàn, không crash DB |
| `API1-TC26` | Stored XSS payload trong trường `name` | Security — `SEC-04` XSS | `{"name":"<script>alert('xss')</script>","email":"xss_name@eshop.com","password":"Password1!"}` | `400` | Từ chối hoặc sanitize ký tự HTML nguy hiểm |
| `API1-TC27` | Mass Assignment — Chèn `"role": "admin"` vào body | Security — `SEC-06` / `API3:2023` | `{"name":"Hacker","email":"mass_assign@eshop.com","password":"Password1!","role":"admin"}` | `200` | Phải bỏ qua trường `role` (mặc định là `user`) hoặc từ chối |
| `API1-TC28` | Kiểm tra mật khẩu không bị trả về trong response | Security — `SEC-01` Data Exposure | `{"name":"Safe User","email":"no_pwd_leak@eshop.com","password":"Password1!"}` | `200` | Response JSON tuyệt đối không chứa field `password` |
| `API1-TC29` | Thiếu `password` / `password` rỗng | Domain + Security | `{"name":"No Pwd","email":"nopwd@eshop.com","password":""}` | `400` | Từ chối, không cho tạo tài khoản không mật khẩu |
| `API1-TC30` | Sai kiểu dữ liệu (`email` là số, `password` là object) | Security — Type Confusion | `{"name":12345,"email":99999,"password":{"$ne":""}}` | `400` | Từ chối với `400`, không gây `500 Internal Server Error` |
| `API1-TC31` | Gửi `confirmPassword` không khớp với `password` | Domain — FR-01 Spec | `{"name":"Mismatch","email":"mismatch@eshop.com","password":"Password1!","confirmPassword":"Password2!"}` | `400` | Từ chối vì mật khẩu xác nhận không khớp |

---

## Nhóm 4: Schema Validation & Contract Testing (5 TCs)

| TC ID | Tên Test Case | Trục / Kỹ thuật | Input Payload (`POST /api/register`) | Expected Status | Expected Behavior / Assertion |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `API1-TC32` | Kiểm tra JSON Schema phản hồi thành công (`message`, `id`) | Schema — Success Contract | `{"name":"Schema User","email":"schema_ok@eshop.com","password":"Password1!"}` | `200` | Khớp schema: `message` (string), `id` (integer > 0), đúng kiểu dữ liệu |
| `API1-TC33` | Kiểm tra JSON Schema phản hồi lỗi (`400 Bad Request`) | Schema — Error Contract | `{"name":"","email":"bad","password":"123"}` | `400` | Khớp schema lỗi: có trường `error` hoặc `message` dạng string, không có `stack` |
| `API1-TC34` | Kiểm tra Header `Content-Type: application/json` | Contract — Headers | `{"name":"Header User","email":"header_ok@eshop.com","password":"Password1!"}` | `200` | Response header chứa `application/json` |
| `API1-TC35` | Gửi Body JSON rỗng `{}` | Schema — Empty Object | `{}` | `400` | Từ chối sạch sẽ với `400` và thông báo lỗi JSON hợp lệ |
| `API1-TC36` | Kiểm tra thời gian phản hồi (NFR Performance) | NFR — Latency | `{"name":"Perf User","email":"perf_ok@eshop.com","password":"Password1!"}` | `200` | Thời gian phản hồi `< 2000ms` |
