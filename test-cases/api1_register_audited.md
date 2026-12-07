# API 1 — Human Audit & Refinement Report
## Endpoint: `POST /api/register` (`FR-01: Account Registration` — Pool A)

- **Người kiểm toán (Human Reviewer):** VĂN ĐỨC TUẤN (`23120397`)
- **Tổng số TC AI sinh được rà soát:** **36 TCs** (`API1-TC01` → `API1-TC36`)
- **Thống kê Audit:**
  - **`VALID`:** **20 TCs** (55.6%)
  - **`INCOMPLETE`:** **14 TCs** (38.9%) — chủ yếu thiếu Test Isolation (`{{$timestamp}}` email động gây Ordering flake), thiếu kiểm chứng Side-effect (Mass Assignment `role`), hoặc thiếu ràng buộc 6 tầng assertion.
  - **`INVALID`:** **2 TCs** (5.6%) — `API1-TC01` (sai status code `201` thay vì `200 OK` theo `api_specification.md`), `API1-TC31` (nhầm trường UI `confirmPassword` vào payload API backend).

---

## Bảng Kiểm Toán Chi Tiết 36 Test Cases (Audit Table)

| TC ID | Verdict | Lý do Audit (Đối chiếu Spec / ISTQB / OWASP / Slide) | Bản Sinh Viên Sửa (Refined Expected & Input) |
| :--- | :---: | :--- | :--- |
| `API1-TC01` | **`INVALID`** | `api_specification.md` (1.1) quy định phản hồi thành công là **`200 OK`** (`{"message":"User registered successfully","id":1}`), AI tự suy đoán `201 Created`; đồng thời dùng email tĩnh gây lỗi ở lượt chạy thứ 2. | Sửa Expected Status thành `200`, đổi email thành `valid_user_{{$timestamp}}@eshop.com`, bổ sung 6 tầng assertion (schema + latency + Content-Type). |
| `API1-TC02` | **`INCOMPLETE`** | Dùng email tĩnh `vn_name@eshop.com` → vi phạm Test Isolation (Ordering flake khi chạy lặp Newman). | Đổi email thành `vn_name_{{$timestamp}}@eshop.com`, giữ nguyên tên tiếng Việt có dấu. |
| `API1-TC03` | **`INCOMPLETE`** | Dùng email tĩnh `min_name@eshop.com` → gây flake khi chạy lại. | Đổi email thành `min_name_{{$timestamp}}@eshop.com`. |
| `API1-TC04` | **`VALID`** | Đúng đặc tả FR-01: `name` bắt buộc, không được rỗng → `400`. | Giữ nguyên, bổ sung assertion schema lỗi & latency `< 2000ms`. |
| `API1-TC05` | **`VALID`** | Đúng kỹ thuật Domain Testing: chuỗi chỉ có khoảng trắng phải bị từ chối (`400`). | Giữ nguyên (nhạy bén phát hiện bug thiếu `.trim()` phía backend). |
| `API1-TC06` | **`VALID`** | Thiếu trường bắt buộc `name` → `400`. | Giữ nguyên, bổ sung assertion không rò rỉ stack trace. |
| `API1-TC07` | **`INCOMPLETE`** | `FR-01` không quy định giới hạn cứng 255 ký tự cho `name` (khác `FR-15`), nhưng AI ép `400`. Cần đánh dấu đây là ca biên phòng thủ (chấp nhận `400` hoặc `200` miễn không `500`). | Đổi email động `long_name_{{$timestamp}}@eshop.com`, kiểm tra status là `400` (hoặc không `500`) và ghi chú rõ giới hạn spec. |
| `API1-TC08` | **`VALID`** | `email` rỗng → `400`. | Giữ nguyên. |
| `API1-TC09` | **`VALID`** | Thiếu trường bắt buộc `email` → `400`. | Giữ nguyên. |
| `API1-TC10` | **`VALID`** | `email` thiếu `@` → vi phạm định dạng `user@domain.com` (FR-01) → `400`. | Giữ nguyên. |
| `API1-TC11` | **`VALID`** | `email` thiếu domain sau `@` → `400`. | Giữ nguyên. |
| `API1-TC12` | **`VALID`** | `email` chứa khoảng trắng → `400`. | Giữ nguyên. |
| `API1-TC13` | **`INCOMPLETE`** | Biên hợp lệ `password` đúng 8 ký tự mạnh (`Abcdef1!`) là đúng BVA, nhưng email tĩnh gây Ordering flake. | Đổi email thành `pwd8_{{$timestamp}}@eshop.com`. |
| `API1-TC14` | **`VALID`** | Biên dưới không hợp lệ `password` 7 ký tự (`Abcde1!`) → `400` theo FR-01. | Giữ nguyên. |
| `API1-TC15` | **`VALID`** | `password` thiếu chữ hoa → `400` theo yêu cầu mật khẩu mạnh FR-01. | Giữ nguyên. |
| `API1-TC16` | **`VALID`** | `password` thiếu chữ thường → `400` theo FR-01. | Giữ nguyên. |
| `API1-TC17` | **`VALID`** | `password` thiếu chữ số → `400` theo FR-01. | Giữ nguyên. |
| `API1-TC18` | **`VALID`** | `password` thiếu ký tự đặc biệt (`@$!%*?&`) → `400` theo FR-01. | Giữ nguyên. |
| `API1-TC19` | **`INCOMPLETE`** | AI chỉ kỳ vọng `409 Conflict`, trong khi EShop API trả `400` hoặc `409` cho lỗi trùng email; chưa kiểm tra Error Schema. | Chấp nhận status thuộc `[400, 409]` và bắt buộc có thông báo lỗi JSON hợp lệ (không trả `200`/`500`). |
| `API1-TC20` | **`VALID`** | Trùng email Admin (`admin@eshop.com`) → phải từ chối (`400`/`409`). | Giữ nguyên, chấp nhận `[400, 409]`. |
| `API1-TC21` | **`VALID`** | Trùng email khác chữ hoa/thường (`TEST@ESHOP.COM`) → phải từ chối (`400`/`409`) để tránh duplicate account. | Giữ nguyên, chấp nhận `[400, 409]`. |
| `API1-TC22` | **`INCOMPLETE`** | Email tĩnh `state_ok@eshop.com` và AI chỉ mô tả ý tưởng gọi `POST /api/login` nhưng chưa thiết kế chuỗi biến token/email truyền giữa 2 request. | Đổi sang email động `state_ok_{{$timestamp}}@eshop.com`, lưu vào collection variable `registeredEmail` và nối chuỗi thực thi sang request `POST /api/login`. |
| `API1-TC23` | **`VALID`** | State transition rollback: đăng ký thất bại với password yếu (`"123"`) thì không được phép tạo user trong DB (`POST /api/login` sau đó phải `401`). | Giữ nguyên và dùng email động `fail_state_{{$timestamp}}@eshop.com`. |
| `API1-TC24` | **`VALID`** | SQL Injection ở trường `email` (`' OR '1'='1`) → `400`, không gây `500`. | Giữ nguyên. |
| `API1-TC25` | **`INCOMPLETE`** | SQLi ở `name` dùng email tĩnh `sqli_name@eshop.com` và chưa kiểm chứng bảng `users` vẫn còn nguyên vẹn sau request. | Đổi sang email động `sqli_name_{{$timestamp}}@eshop.com`, khẳng định không `500` và kiểm tra DB không bị ảnh hưởng. |
| `API1-TC26` | **`INCOMPLETE`** | Theo `SEC-04`, hệ thống có thể từ chối (`400`) hoặc escape khi lưu/hiển thị; chỉ ép `400` mà không kiểm tra phản hồi trả về có echo nguyên `<script>` không là chưa đủ. | Đổi email động `xss_name_{{$timestamp}}@eshop.com`, kiểm tra nếu trả `400` là tốt nhất hoặc không echo unescaped `<script>` trong response. |
| `API1-TC27` | **`INCOMPLETE`** | **Weak Assertion (Slide 9):** AI gửi `"role":"admin"` nhưng chỉ kiểm tra status `200` của `POST /api/register`, hoàn toàn không kiểm tra user tạo ra có thực sự bị nâng quyền thành `admin` hay không! | Đổi email động `mass_assign_{{$timestamp}}@eshop.com`; bổ sung ca mở rộng `API1-EXT-01` để đăng nhập và giải mã JWT + gọi endpoint Admin nhằm xác minh `role` phải là `user`. |
| `API1-TC28` | **`INCOMPLETE`** | Dùng email tĩnh `no_pwd_leak@eshop.com`. | Đổi sang email động `no_pwd_leak_{{$timestamp}}@eshop.com`, khẳng định response JSON không chứa key `password` hay giá trị mật khẩu gốc. |
| `API1-TC29` | **`VALID`** | `password` rỗng `""` → `400`. | Giữ nguyên. |
| `API1-TC30` | **`VALID`** | Sai kiểu dữ liệu (Type Confusion: số & object) → `400`, không crash `500`. | Giữ nguyên. |
| `API1-TC31` | **`INVALID`** | **Nhầm đặc tả UI sang API:** `api_specification.md` (1.1) chỉ nhận `{ name, email, password }`, không có trường `confirmPassword` ở Backend API (`confirmPassword` là kiểm tra ở form Frontend FR-01). | Thay thế bằng ca kiểm thử `password: null` (kiểu `null` trên trường bắt buộc → phải trả `400`, không `500`). |
| `API1-TC32` | **`INCOMPLETE`** | Email tĩnh `schema_ok@eshop.com` và chưa định nghĩa JSON Schema `ajv` cụ thể (`additionalProperties`, `required`). | Đổi email động `schema_ok_{{$timestamp}}@eshop.com` và dùng JSON Schema `ajv` kiểm tra chặt `message` (string) + `id` (integer >= 1). |
| `API1-TC33` | **`VALID`** | Kiểm tra Error Contract Schema (`400` + JSON có `error`/`message` + không có `stack`). | Giữ nguyên. |
| `API1-TC34` | **`INCOMPLETE`** | Email tĩnh `header_ok@eshop.com`. | Đổi email động `header_ok_{{$timestamp}}@eshop.com` và kiểm tra header `Content-Type` chứa `application/json`. |
| `API1-TC35` | **`VALID`** | Gửi body rỗng `{}` → `400` với JSON error hợp lệ. | Giữ nguyên. |
| `API1-TC36` | **`INCOMPLETE`** | Email tĩnh `perf_ok@eshop.com`. | Đổi email động `perf_ok_{{$timestamp}}@eshop.com` và áp dụng ngưỡng latency `< 2000ms` cho **tất cả** request chứ không chỉ riêng TC36. |
