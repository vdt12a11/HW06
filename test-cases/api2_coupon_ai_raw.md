# API 2 — AI-Generated Test Cases (Raw Draft)
## Endpoint: `POST /api/apply-coupon` (`FR-09: Discount Coupons` — Pool B)

- **Nguồn đặc tả đầu vào:** `eshop-sut/api_specification.md` (Mục 5.1) & `eshop-sut/README.md` (`FR-09` với 5 điều kiện C1–C5, `SEC-02`, `SEC-05`)
- **Phương pháp sinh:** Step-by-step prompting theo 4 trục: (1) Domain Partitions & BVA, (2) State Transitions, (3) Security (`SEC-02`, `SEC-05`, OWASP API Top 10), (4) Schema Validation.
- **Tổng số test cases AI sinh:** **36 test cases** (`API2-TC01` → `API2-TC36`).

---

## Nhóm 1: Domain Partitions & Boundary Value Analysis (18 TCs)

| TC ID | Tên Test Case | Trục / Kỹ thuật | Input Payload (`POST /api/apply-coupon`) | Expected Status | Expected Behavior / Assertion |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `API2-TC01` | Áp dụng mã `SAVE10` (percent 10%) hợp lệ | Domain — Valid Percent | `{"code":"SAVE10","total_amount":500000,"user_id":2}` | `200` | `discount_amount = 50000`, `final_amount = 450000` |
| `API2-TC02` | Áp dụng mã `BIGBUY` (fixed 50,000₫) hợp lệ | Domain — Valid Fixed | `{"code":"BIGBUY","total_amount":600000,"user_id":2}` | `200` | `discount_amount = 50000`, `final_amount = 550000` |
| `API2-TC03` | Áp dụng mã `VIP100` (fixed 100,000₫) hợp lệ | Domain — Valid Fixed | `{"code":"VIP100","total_amount":400000,"user_id":2}` | `200` | `discount_amount = 100000`, `final_amount = 300000` |
| `API2-TC04` | `SAVE10` tại đúng biên `min_order_amount = 300000` (C3 `>=`) | Domain — BVA Exact Min | `{"code":"SAVE10","total_amount":300000,"user_id":2}` | `200` | Đạt ngưỡng `>= 300000`: `discount_amount = 30000`, `final_amount = 270000` |
| `API2-TC05` | `SAVE10` dưới biên `min_order_amount` (`299999`) | Domain — BVA Min-1 | `{"code":"SAVE10","total_amount":299999,"user_id":2}` | `400` | Từ chối do chưa đạt ngưỡng tối thiểu 300,000₫ (C3) |
| `API2-TC06` | `SAVE10` trên biên `min_order_amount` (`300001`) | Domain — BVA Min+1 | `{"code":"SAVE10","total_amount":300001,"user_id":2}` | `200` | `discount_amount = 30000.1`, `final_amount = 270000.9` |
| `API2-TC07` | `BIGBUY` tại đúng biên `min_order_amount = 500000` (C3 `>=`) | Domain — BVA Exact Min | `{"code":"BIGBUY","total_amount":500000,"user_id":2}` | `200` | `discount_amount = 50000`, `final_amount = 450000` |
| `API2-TC08` | `BIGBUY` dưới biên `min_order_amount` (`499999`) | Domain — BVA Min-1 | `{"code":"BIGBUY","total_amount":499999,"user_id":2}` | `400` | Từ chối do chưa đạt ngưỡng 500,000₫ (C3) |
| `API2-TC09` | Mã không tồn tại trong hệ thống (`NOTEXIST99`) | Domain — Invalid C1 | `{"code":"NOTEXIST99","total_amount":500000,"user_id":2}` | `404` | Từ chối do mã không tồn tại (C1) |
| `API2-TC10` | `code` rỗng (`""`) | Domain — Invalid Empty | `{"code":"","total_amount":500000,"user_id":2}` | `400` | Từ chối do thiếu mã giảm giá |
| `API2-TC11` | Thiếu trường `code` | Domain — Missing Required | `{"total_amount":500000,"user_id":2}` | `400` | Từ chối do thiếu trường `code` |
| `API2-TC12` | `code` chỉ chứa khoảng trắng (`"   "`) | Domain — Invalid Whitespace | `{"code":"   ","total_amount":500000,"user_id":2}` | `400` | Từ chối |
| `API2-TC13` | `code` viết chữ thường (`"save10"`) | Domain — Case Variant | `{"code":"save10","total_amount":500000,"user_id":2}` | `200` | Chấp nhận không phân biệt hoa thường |
| `API2-TC14` | `total_amount = 0` | Domain — BVA Zero | `{"code":"SAVE10","total_amount":0,"user_id":2}` | `400` | Từ chối (không đạt ngưỡng & tổng tiền bằng 0) |
| `API2-TC15` | `total_amount` âm (`-500000`) | Domain — Invalid Negative | `{"code":"SAVE10","total_amount":-500000,"user_id":2}` | `400` | Từ chối, không được sinh giảm giá âm |
| `API2-TC16` | Thiếu trường `total_amount` | Domain — Missing Required | `{"code":"SAVE10","user_id":2}` | `400` | Từ chối |
| `API2-TC17` | `total_amount` sai kiểu chuỗi (`"abc"`) | Domain — Invalid Type | `{"code":"SAVE10","total_amount":"abc","user_id":2}` | `400` | Từ chối, không trả về `NaN` hay `500` |
| `API2-TC18` | `total_amount` rất lớn (`1000000000` — 1 tỷ ₫) | Domain — BVA Large | `{"code":"SAVE10","total_amount":1000000000,"user_id":2}` | `200` | `discount_amount = 100000000`, `final_amount = 900000000` |

---

## Nhóm 2: State Transitions & Quota Rules (5 TCs)

| TC ID | Tên Test Case | Trục / Kỹ thuật | Input Payload (`POST /api/apply-coupon`) | Expected Status | Expected Behavior / Assertion |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `API2-TC19` | Mã đã hết hạn sử dụng (`EXPIRED`, `expired_at = 2020-01-01`) | State — Expired (C2) | `{"code":"EXPIRED","total_amount":500000,"user_id":2}` | `400` | Từ chối do mã đã hết hạn sử dụng (C2) |
| `API2-TC20` | Dùng mã `SAVE10` vượt giới hạn `max_uses_per_user = 1` (lần 2) | State — Quota Exceeded (C5) | Gọi `SAVE10` lần 1 → `200`; gọi lại lần 2 cùng user | `400` | Lần 1 thành công, lần 2 bị từ chối vì đã hết lượt dùng (C5) |
| `API2-TC21` | Dùng mã `VIP100` với `max_uses_per_user = 2` (lần 1, 2 OK → lần 3 bị chặn) | State — Multi-Use Quota (C5) | Gọi `VIP100` 3 lần liên tiếp cùng user | `200, 200, 400` | 2 lần đầu thành công, lần 3 bị từ chối (C5) |
| `API2-TC22` | Cô lập lượt dùng giữa 2 người dùng khác nhau (User A dùng hết → User B vẫn dùng được) | State — Per-User Isolation | User A dùng `SAVE10` → User B dùng `SAVE10` | `200` | User B vẫn áp dụng thành công vì hạn mức tính theo từng user |
| `API2-TC23` | Thiếu `user_id` trong body khi có JWT hợp lệ | State — Missing Body UserId | `{"code":"SAVE10","total_amount":500000}` | `400` | Hoặc lấy `user_id` từ JWT hoặc từ chối rõ ràng |

---

## Nhóm 3: Security Testing (`SEC-02`, `SEC-05`, OWASP API Top 10) (8 TCs)

| TC ID | Tên Test Case | Trục / Kỹ thuật | Input Payload & Header | Expected Status | Expected Behavior / Assertion |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `API2-TC24` | Thiếu header `Authorization` (chưa đăng nhập — C4 / `SEC-02`) | Security — `API2:2023` AuthN | Không gửi `Authorization`; `{"code":"SAVE10","total_amount":500000,"user_id":2}` | `400` | Từ chối vì chưa đăng nhập (C4) |
| `API2-TC25` | JWT Token giả mạo / sai chữ ký (`Bearer invalid.token.here`) | Security — `API2:2023` AuthN | `Authorization: Bearer invalid.token.here` | `401` | Từ chối với `401 Unauthorized` |
| `API2-TC26` | BOLA / IDOR — User A gửi `user_id` của User B (Admin `user_id: 1`) | Security — `API1:2023` BOLA | JWT của User thường, body `{"code":"SAVE10","total_amount":500000,"user_id":1}` | `403` | Từ chối hành vi mạo danh `user_id` người khác |
| `API2-TC27` | SQL Injection trong `code` (`' OR '1'='1`) | Security — `SEC-05` SQLi | `{"code":"' OR '1'='1","total_amount":500000,"user_id":2}` | `400` | Từ chối sạch sẽ, không áp dụng được mã ngẫu nhiên từ DB |
| `API2-TC28` | SQL Injection UNION trong `code` (`' UNION SELECT ...--`) | Security — `SEC-05` SQLi | `{"code":"' UNION SELECT 1,'HACK','percent',99,0,'2099-12-31',99,1--","total_amount":500000,"user_id":2}` | `400` | Từ chối, không bị tiêm giảm giá 99% |
| `API2-TC29` | XSS payload trong `code` (`<script>alert(1)</script>`) | Security — `SEC-04` XSS | `{"code":"<script>alert(1)</script>","total_amount":500000,"user_id":2}` | `400` | Từ chối, không echo unescaped HTML |
| `API2-TC30` | Mass Assignment — chèn `discount_amount: 500000, final_amount: 0` vào body | Security — `API3:2023` BOPLA | `{"code":"SAVE10","total_amount":500000,"user_id":2,"discount_amount":500000,"final_amount":0}` | `200` | Bỏ qua giá trị giả mạo; trả về đúng `discount_amount = 50000`, `final_amount = 450000` |
| `API2-TC31` | Type Confusion (`code` là object `{"$ne":""}`, `user_id` là array) | Security — Type Confusion | `{"code":{"$ne":""},"total_amount":500000,"user_id":[1,2]}` | `400` | Từ chối với `400`, không gây `500` |

---

## Nhóm 4: Schema Validation & Contract Testing (5 TCs)

| TC ID | Tên Test Case | Trục / Kỹ thuật | Input Payload (`POST /api/apply-coupon`) | Expected Status | Expected Behavior / Assertion |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `API2-TC32` | Kiểm tra JSON Schema phản hồi thành công (`discount_amount`, `final_amount`) | Schema — Success Contract | `{"code":"SAVE10","total_amount":500000,"user_id":2}` | `200` | Khớp JSON Schema `ajv`: `discount_amount` (number >= 0), `final_amount` (number >= 0), `discount_amount + final_amount === total_amount` |
| `API2-TC33` | Kiểm tra JSON Schema phản hồi lỗi (`400`/`404`) | Schema — Error Contract | `{"code":"EXPIRED","total_amount":500000,"user_id":2}` | `400` | Có trường `error`/`message` dạng string, không có `stack` |
| `API2-TC34` | Kiểm tra Header `Content-Type: application/json` | Contract — Headers | `{"code":"SAVE10","total_amount":500000,"user_id":2}` | `200` | Header chứa `application/json` |
| `API2-TC35` | Gửi Body JSON rỗng `{}` | Schema — Empty Object | `{}` | `400` | Từ chối với `400` và JSON lỗi hợp lệ |
| `API2-TC36` | Kiểm tra thời gian phản hồi (NFR Performance) | NFR — Latency | `{"code":"BIGBUY","total_amount":600000,"user_id":2}` | `200` | Latency `< 2000ms` |
