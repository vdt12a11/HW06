# API 2 — Human Audit & Refinement Report
## Endpoint: `POST /api/apply-coupon` (`FR-09: Discount Coupons` — Pool B)

- **Người kiểm toán (Human Reviewer):** VĂN ĐỨC TUẤN (`23120397`)
- **Tổng số TC AI sinh được rà soát:** **36 TCs** (`API2-TC01` → `API2-TC36`)
- **Thống kê Audit:**
  - **`VALID`:** **19 TCs** (52.8%)
  - **`INCOMPLETE`:** **15 TCs** (41.7%) — chủ yếu do hardcode `user_id: 2` trên nhiều ca `SAVE10`/`BIGBUY` (vốn có `max_uses_per_user = 1` gây **Ordering flake**), thiếu chuẩn hóa `[400, 404]` cho mã không tồn tại, và thiếu 6 tầng assertion.
  - **`INVALID`:** **2 TCs** (5.6%) — `API2-TC24` (nhầm status `400` thay vì `401 Unauthorized` khi thiếu JWT theo `SEC-02` & Slide 17/24), `API2-TC23` (ép lỗi `400` khi thiếu `user_id` trong body dù API chuẩn bảo mật nên lấy `user_id` trực tiếp từ JWT).

---

## Bảng Kiểm Toán Chi Tiết 36 Test Cases (Audit Table)

| TC ID | Verdict | Lý do Audit (Đối chiếu Spec / ISTQB / OWASP / Slide) | Bản Sinh Viên Sửa (Refined Expected & Input) |
| :--- | :---: | :--- | :--- |
| `API2-TC01` | **`INCOMPLETE`** | Dùng `user_id: 2` cố định → gây Ordering flake nếu dùng chung với các TC `SAVE10` khác (`max_uses_per_user = 1`). | Dùng `user_id` động (đăng ký/tạo mới user sạch trong Pre-request hoặc tách user riêng), bổ sung 6 tầng assertion + kiểm tra chính xác `discount_amount = 50000`, `final_amount = 450000`. |
| `API2-TC02` | **`INCOMPLETE`** | Hardcode `user_id: 2` cho `BIGBUY` (`max_uses_per_user = 1`). | Dùng `user_id` cô lập, kiểm tra `discount_amount = 50000`, `final_amount = 550000`. |
| `API2-TC03` | **`INCOMPLETE`** | Hardcode `user_id: 2` cho `VIP100`. | Dùng `user_id` cô lập, kiểm tra `discount_amount = 100000`, `final_amount = 300000`. |
| `API2-TC04` | **`INCOMPLETE`** | Biên chính xác `total_amount = 300000` (`>= min_order_amount`, C3) rất tốt để bắt lỗi toán tử `>` vs `>=`, nhưng dùng chung `user_id: 2` với TC01! | Dùng `user_id` cô lập, khẳng định `200`, `discount_amount = 30000`, `final_amount = 270000`. |
| `API2-TC05` | **`VALID`** | Biên dưới không hợp lệ `299999 < 300000` (C3) → `400`. | Giữ nguyên, bổ sung Error Schema & latency `< 2000ms`. |
| `API2-TC06` | **`INCOMPLETE`** | Hardcode `user_id: 2` trùng với TC01/TC04. | Dùng `user_id` cô lập, khẳng định `discount_amount + final_amount === 300001`. |
| `API2-TC07` | **`INCOMPLETE`** | Biên chính xác `BIGBUY = 500000` (C3 `>=`) rất hay, nhưng trùng `user_id: 2` với TC02. | Dùng `user_id` cô lập, khẳng định `200`, `discount_amount = 50000`, `final_amount = 450000`. |
| `API2-TC08` | **`VALID`** | Biên dưới `BIGBUY = 499999 < 500000` → `400`. | Giữ nguyên. |
| `API2-TC09` | **`INCOMPLETE`** | AI chỉ chấp nhận `404` cho mã không tồn tại; nhiều API REST trả `400` hoặc `404`. | Chấp nhận `[400, 404]` kèm Error Schema hợp lệ. |
| `API2-TC10` | **`VALID`** | `code` rỗng `""` → `400`. | Giữ nguyên, chấp nhận `[400, 404]`. |
| `API2-TC11` | **`VALID`** | Thiếu `code` → `400`. | Giữ nguyên, chấp nhận `[400, 404]`. |
| `API2-TC12` | **`VALID`** | `code` chỉ có khoảng trắng `"   "` → `400`/`404`. | Giữ nguyên, chấp nhận `[400, 404]`. |
| `API2-TC13` | **`INCOMPLETE`** | Spec `FR-09` không quy định case-insensitive cho `code`; SQLite mặc định phân biệt hoa thường. | Kiểm tra hành vi nhất quán (`200` nếu hệ thống normalize, hoặc `400`/`404` nếu case-sensitive — tuyệt đối không `500`). |
| `API2-TC14` | **`VALID`** | `total_amount = 0` → `400`. | Giữ nguyên. |
| `API2-TC15` | **`VALID`** | `total_amount` âm (`-500000`) → `400` (không được trả giảm giá âm). | Giữ nguyên. |
| `API2-TC16` | **`VALID`** | Thiếu `total_amount` → `400`. | Giữ nguyên. |
| `API2-TC17` | **`VALID`** | `total_amount` là chuỗi `"abc"` → `400` (không trả `NaN` hay `500`). | Giữ nguyên. |
| `API2-TC18` | **`INCOMPLETE`** | Hardcode `user_id: 2` trùng với các ca `SAVE10` trước. | Dùng `user_id` cô lập, khẳng định `discount_amount = 100000000`, `final_amount = 900000000`. |
| `API2-TC19` | **`VALID`** | Mã `EXPIRED` (`2020-01-01`, điều kiện C2) → `400`. | Giữ nguyên. |
| `API2-TC20` | **`INCOMPLETE`** | Cần chuỗi 2 bước độc lập trên 1 user mới tạo để đảm bảo lần 1 `200` và lần 2 `400` (C5). | Chuyển sang folder State & Security với user đăng ký mới riêng cho TC20. |
| `API2-TC21` | **`INCOMPLETE`** | Cần chuỗi 3 bước trên 1 user mới tạo cho `VIP100` (`max_uses = 2`): lần 1 `200`, lần 2 `200`, lần 3 `400` (C5). | Chuyển sang folder State & Security với user mới riêng cho TC21. |
| `API2-TC22` | **`INCOMPLETE`** | Cần 2 user cô lập (User A & User B mới tạo) để kiểm chứng hạn mức per-user. | Chuyển sang folder State & Security với 2 tài khoản độc lập. |
| `API2-TC23` | **`INVALID`** | AI ép `400` khi thiếu `user_id` trong body dù có JWT hợp lệ; theo nguyên tắc bảo mật API, server **nên** lấy `user_id` từ JWT thay vì bắt client gửi `user_id` trong body. | Chấp nhận `[200, 400]` (ưu tiên `200` nếu lấy từ JWT hoặc `400` nếu yêu cầu tường minh — không `500`). |
| `API2-TC24` | **`INVALID`** | **Sai mã HTTP bảo mật (`SEC-02` / `API2:2023` / Slide 17 & 24):** Thiếu JWT Token (C4) phải trả **`401 Unauthorized`**, không phải `400 Bad Request`. | Sửa Expected Status thành **`401`** (chấp nhận đúng chuẩn AuthN). |
| `API2-TC25` | **`VALID`** | JWT sai chữ ký (`Bearer invalid.token.here`) → **`401`**. | Giữ nguyên (`401`/`403`, ưu tiên `401`). |
| `API2-TC26` | **`VALID`** | BOLA / IDOR (`API1:2023`): User A gửi `user_id: 1` (Admin) → phải từ chối **`403`** hoặc bỏ qua `user_id` trong body. | Giữ nguyên — chuyển sang folder State & Security để kiểm chứng rõ với JWT của User A. |
| `API2-TC27` | **`VALID`** | SQLi `' OR '1'='1` trong `code` → `[400, 404]`, không áp dụng nhầm mã trong DB. | Giữ nguyên. |
| `API2-TC28` | **`VALID`** | SQLi UNION trong `code` → `[400, 404]`, không bị tiêm giảm giá 99%. | Giữ nguyên. |
| `API2-TC29` | **`VALID`** | XSS payload trong `code` → `[400, 404]`, không echo unescaped HTML. | Giữ nguyên. |
| `API2-TC30` | **`INCOMPLETE`** | Mass Assignment `discount_amount: 500000, final_amount: 0` dùng `user_id: 2` trùng với các ca `SAVE10` khác. | Dùng `user_id` cô lập, khẳng định `discount_amount === 50000` và `final_amount === 450000`. |
| `API2-TC31` | **`VALID`** | Type Confusion (`code` object, `user_id` array) → `[400, 404]`, không `500`. | Giữ nguyên. |
| `API2-TC32` | **`INCOMPLETE`** | Hardcode `user_id: 2` trùng `SAVE10` và chưa định nghĩa JSON Schema `ajv` chi tiết. | Dùng `user_id` cô lập và validate bằng `ajv` (`discount_amount`, `final_amount` đều là `number >= 0`). |
| `API2-TC33` | **`VALID`** | Error Contract Schema cho mã hết hạn `EXPIRED` → `400` + JSON lỗi không stack trace. | Giữ nguyên. |
| `API2-TC34` | **`INCOMPLETE`** | Hardcode `user_id: 2` trùng `SAVE10`. | Dùng `user_id` cô lập, khẳng định `Content-Type` chứa `application/json`. |
| `API2-TC35` | **`VALID`** | Body rỗng `{}` → `[400, 404]`. | Giữ nguyên. |
| `API2-TC36` | **`INCOMPLETE`** | Hardcode `user_id: 2` trùng `BIGBUY`. | Dùng `user_id` cô lập và áp dụng ngưỡng latency `< 2000ms` cho toàn bộ suite. |
