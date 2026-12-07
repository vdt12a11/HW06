# API 3 — AI-Generated Test Cases (Raw Draft)
## Endpoint: `POST /api/products` *(+ vòng đời CRUD `GET/PUT/DELETE /api/products/:id`)* (`FR-15` & `FR-12` — Pool C)

- **Nguồn đặc tả đầu vào:** `eshop-sut/api_specification.md` (Mục 3.2, 3.3) & `eshop-sut/README.md` (`FR-12`, `FR-15`, `SEC-02`–`SEC-05`)
- **Phương pháp sinh:** Step-by-step prompting theo 4 trục: (1) Domain Partitions & BVA, (2) State Transitions (CRUD), (3) Security (`FR-12`, `SEC-02`–`SEC-05`, OWASP API Top 10), (4) Schema Validation.
- **Tổng số test cases AI sinh:** **36 test cases** (`API3-TC01` → `API3-TC36`).

---

## Nhóm 1: Domain Partitions & Boundary Value Analysis (18 TCs)

| TC ID | Tên Test Case | Trục / Kỹ thuật | Input Payload (`POST /api/products` với Admin JWT) | Expected Status | Expected Behavior / Assertion |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `API3-TC01` | Thêm sản phẩm hợp lệ đầy đủ các trường | Domain — Valid EP | `{"name":"Laptop Dell XPS 15","price":35000000,"description":"Cao cấp","imageUrl":"https://placehold.co/400x400/png","category_id":1}` | `201` | Tạo thành công, trả về `id` sản phẩm mới |
| `API3-TC02` | `name` có dấu tiếng Việt hợp lệ | Domain — Valid Unicode | `{"name":"Tai nghe chống ồn không dây","price":2500000,"description":"Âm thanh Hi-Res","imageUrl":"","category_id":1}` | `200` | Tạo thành công |
| `API3-TC03` | `name` biên tối thiểu (1 ký tự) | Domain — BVA Min | `{"name":"X","price":10000,"description":"","imageUrl":"","category_id":1}` | `200` | Tạo thành công |
| `API3-TC04` | `name` biên tối đa hợp lệ (đúng 255 ký tự) | Domain — BVA Max (255) | `{"name":"<255 chars>","price":100000,"description":"Max 255","imageUrl":"","category_id":1}` | `200` | Hợp lệ theo FR-15 (tối đa 255 ký tự) |
| `API3-TC05` | `name` vượt biên tối đa (256 ký tự) | Domain — BVA Max+1 (256) | `{"name":"<256 chars>","price":100000,"description":"Over 255","imageUrl":"","category_id":1}` | `400` | Từ chối vì vượt quá 255 ký tự (FR-15) |
| `API3-TC06` | `name` rỗng (`""`) | Domain — Invalid Empty | `{"name":"","price":100000,"description":"Empty","imageUrl":"","category_id":1}` | `400` | Từ chối vì tên sản phẩm là bắt buộc |
| `API3-TC07` | `name` chỉ chứa khoảng trắng (`"   "`) | Domain — Invalid Whitespace | `{"name":"   ","price":100000,"description":"WS","imageUrl":"","category_id":1}` | `400` | Từ chối |
| `API3-TC08` | Thiếu trường `name` | Domain — Missing Required | `{"price":100000,"description":"No name","imageUrl":"","category_id":1}` | `400` | Từ chối |
| `API3-TC09` | `price` biên dương tối thiểu (`1`) | Domain — BVA Min Valid (> 0) | `{"name":"SP Giá 1đ","price":1,"description":"Min price","imageUrl":"","category_id":1}` | `200` | Hợp lệ theo FR-15 (`price > 0`) |
| `API3-TC10` | `price = 0` (biên không hợp lệ) | Domain — BVA Zero | `{"name":"SP Giá 0đ","price":0,"description":"Zero","imageUrl":"","category_id":1}` | `400` | Từ chối vì giá phải là số dương (`> 0`) |
| `API3-TC11` | `price` âm (`-50000`) | Domain — Invalid Negative | `{"name":"SP Giá Âm","price":-50000,"description":"Neg","imageUrl":"","category_id":1}` | `400` | Từ chối vì giá âm |
| `API3-TC12` | Thiếu trường `price` | Domain — Missing Required | `{"name":"SP Thiếu Giá","description":"No price","imageUrl":"","category_id":1}` | `400` | Từ chối |
| `API3-TC13` | `price` sai kiểu chuỗi (`"mot tram"`) | Domain — Invalid Type | `{"name":"SP Sai Kiểu Giá","price":"mot tram","description":"","imageUrl":"","category_id":1}` | `400` | Từ chối, không lưu giá `NaN`/`null` |
| `API3-TC14` | `price` giá trị `null` | Domain — Invalid Null | `{"name":"SP Null Giá","price":null,"description":"","imageUrl":"","category_id":1}` | `400` | Từ chối |
| `API3-TC15` | `price` rất lớn (`999999999`) | Domain — BVA Large | `{"name":"SP Cao Cấp","price":999999999,"description":"Luxury","imageUrl":"","category_id":1}` | `200` | Tạo thành công |
| `API3-TC16` | `category_id` không tồn tại (`999999`) | Domain — Invalid FK | `{"name":"SP Sai DM","price":100000,"description":"","imageUrl":"","category_id":999999}` | `400` | Từ chối vì danh mục phải chọn từ danh sách có sẵn (FR-15) |
| `API3-TC17` | Thiếu trường `category_id` | Domain — Missing Required | `{"name":"SP Thiếu DM","price":100000,"description":"","imageUrl":""}` | `400` | Từ chối vì danh mục là bắt buộc |
| `API3-TC18` | Bỏ qua các trường tùy chọn (`description`, `imageUrl`) | Domain — Optional Omitted | `{"name":"SP Tối Giản","price":50000,"category_id":1}` | `200` | Tạo thành công |

---

## Nhóm 2: State Transitions & CRUD Lifecycle (5 TCs)

| TC ID | Tên Test Case | Trục / Kỹ thuật | Luồng thao tác | Expected Status | Expected Behavior / Assertion |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `API3-TC19` | `POST /api/products` → `GET /api/products/:id` (Verify Side-Effect) | State — Create → Read | Tạo sản phẩm mới rồi gọi `GET /api/products/:id` | `200, 200` | Dữ liệu đọc lại khớp 100% `name`, `price`, `category_id` vừa tạo |
| `API3-TC20` | `PUT /api/products/1` cập nhật tên & giá sản phẩm | State — Update | Gọi `PUT /api/products/1` đổi `name` và `price` | `200` | Sản phẩm đổi đúng giá trị mới |
| `API3-TC21` | `DELETE /api/products/1` → `GET /api/products/1` trả `404` | State — Delete → Not Found | Xóa sản phẩm rồi đọc lại bằng `GET` | `200, 404` | Xóa thành công và `GET` sau đó trả `404` |
| `API3-TC22` | `PUT /api/products/999999` (ID không tồn tại) | State — Update Missing | Gửi `PUT` cho ID không tồn tại | `404` | Trả về `404 Not Found` |
| `API3-TC23` | `DELETE /api/products/999999` (ID không tồn tại) | State — Delete Missing | Gửi `DELETE` cho ID không tồn tại | `404` | Trả về `404 Not Found` |

---

## Nhóm 3: Security Testing (`FR-12`, `SEC-02`–`SEC-05`, OWASP API Top 10) (8 TCs)

| TC ID | Tên Test Case | Trục / Kỹ thuật | Payload & Auth Header | Expected Status | Expected Behavior / Assertion |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `API3-TC24` | `POST /api/products` không có `Authorization` header | Security — `SEC-02` / `API2:2023` | Không gửi JWT | `401` | Từ chối với `401 Unauthorized` |
| `API3-TC25` | `POST /api/products` với JWT giả mạo / sai chữ ký | Security — `SEC-02` / `API2:2023` | `Authorization: Bearer fake.jwt.token` | `401` | Từ chối với `401 Unauthorized` |
| `API3-TC26` | **RBAC/BFLA:** User thường (`role="user"`) gọi `POST /api/products` | Security — `SEC-03` / `API5:2023` | JWT của `test@eshop.com` (`role="user"`) | `400` | Từ chối không cho user thường tạo sản phẩm |
| `API3-TC27` | **RBAC/BFLA:** User thường gọi `PUT /api/products/:id` | Security — `SEC-03` / `API5:2023` | JWT của `test@eshop.com` | `403` | Từ chối với `403 Forbidden` |
| `API3-TC28` | **RBAC/BFLA:** User thường gọi `DELETE /api/products/:id` | Security — `SEC-03` / `API5:2023` | JWT của `test@eshop.com` | `403` | Từ chối với `403 Forbidden` |
| `API3-TC29` | SQL Injection trong `name` (`'; DROP TABLE products;--`) | Security — `SEC-05` SQLi | `{"name":"Test'); DROP TABLE products;--","price":10000,"category_id":1}` | `200` | Xử lý an toàn bằng Parameterized Query, không crash DB |
| `API3-TC30` | Stored XSS trong `name` & `description` | Security — `SEC-04` XSS | `{"name":"<script>alert('xss')</script>","price":10000,"description":"<img src=x onerror=alert(1)>","category_id":1}` | `400` | Từ chối hoặc sanitize ký tự HTML nguy hiểm |
| `API3-TC31` | SSRF / Dangerous URI trong `imageUrl` (`javascript:alert(1)`) | Security — `API7:2023` SSRF/XSS | `{"name":"SSRF Test","price":10000,"imageUrl":"javascript:alert(1)","category_id":1}` | `400` | Từ chối URL không hợp lệ / scheme nguy hiểm |

---

## Nhóm 4: Schema Validation & Contract Testing (5 TCs)

| TC ID | Tên Test Case | Trục / Kỹ thuật | Input Payload | Expected Status | Expected Behavior / Assertion |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `API3-TC32` | Kiểm tra JSON Schema phản hồi tạo sản phẩm (`POST /api/products`) | Schema — Create Contract | Sản phẩm hợp lệ | `200` | Khớp JSON Schema: `id` (integer >= 1) |
| `API3-TC33` | Kiểm tra JSON Schema phản hồi chi tiết (`GET /api/products/:id`) | Schema — Detail Contract | Đọc sản phẩm vừa tạo | `200` | Có đủ `id`, `name`, `price`, `category_id` đúng kiểu |
| `API3-TC34` | Kiểm tra Header `Content-Type: application/json` | Contract — Headers | Sản phẩm hợp lệ | `200` | Header chứa `application/json` |
| `API3-TC35` | Gửi Body JSON rỗng `{}` lên `POST /api/products` | Schema — Empty Object | `{}` | `400` | Từ chối sạch sẽ với `400`, không stack trace |
| `API3-TC36` | Kiểm tra thời gian phản hồi (NFR Performance) | NFR — Latency | Sản phẩm hợp lệ | `200` | Latency `< 2000ms` |
