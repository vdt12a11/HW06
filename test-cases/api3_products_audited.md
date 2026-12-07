# API 3 — Human Audit & Refinement Report
## Endpoint: `POST /api/products` *(+ CRUD `GET/PUT/DELETE /api/products/:id`)* (`FR-15` & `FR-12` — Pool C)

- **Người kiểm toán (Human Reviewer):** VĂN ĐỨC TUẤN (`23120397`)
- **Tổng số TC AI sinh được rà soát:** **36 TCs** (`API3-TC01` → `API3-TC36`)
- **Thống kê Audit:**
  - **`VALID`:** **21 TCs** (58.3%)
  - **`INCOMPLETE`:** **12 TCs** (33.3%) — thiếu kiểm tra không làm hỏng dữ liệu mẫu (Test Isolation), thiếu tên sản phẩm động `{{ts}}`, thiếu `[200, 201]` cho create.
  - **`INVALID`:** **3 TCs** (8.3%) — `API3-TC20` & `API3-TC21` sửa/xóa trực tiếp sản phẩm mẫu `id = 1` (phá hủy seed DB + thiếu kiểm chứng quy tắc *chỉ đổi đúng sản phẩm đó* của FR-15!), `API3-TC26` kỳ vọng `400` thay vì `403 Forbidden` cho lỗi phân quyền RBAC (`SEC-03` / `API5:2023`).

---

## Bảng Kiểm Toán Chi Tiết 36 Test Cases (Audit Table)

| TC ID | Verdict | Lý do Audit (Đối chiếu Spec / ISTQB / OWASP / Slide) | Bản Sinh Viên Sửa (Refined Expected & Input) |
| :--- | :---: | :--- | :--- |
| `API3-TC01` | **`INCOMPLETE`** | AI chỉ kỳ vọng `201`, trong khi EShop trả `200` (hoặc `201`); tên tĩnh không đánh dấu timestamp. | Chấp nhận `[200, 201]`, gắn tên động `Laptop Dell XPS 15 {{ts}}`, bổ sung 6 tầng assertion. |
| `API3-TC02` | **`INCOMPLETE`** | Chưa dùng tên động `{{ts}}` và chưa chấp nhận `[200, 201]`. | Đổi tên động, chấp nhận `[200, 201]`. |
| `API3-TC03` | **`INCOMPLETE`** | Chấp nhận `[200, 201]` cho `name` 1 ký tự. | Giữ `name: "X"`, chấp nhận `[200, 201]`. |
| `API3-TC04` | **`INCOMPLETE`** | Đúng biên 255 ký tự (FR-15), cần chấp nhận `[200, 201]`. | Sinh đúng chuỗi 255 ký tự trong data file, chấp nhận `[200, 201]`. |
| `API3-TC05` | **`VALID`** | Vượt biên 256 ký tự → `400` theo FR-15 (tối đa 255 ký tự). | Giữ nguyên. |
| `API3-TC06` | **`VALID`** | `name` rỗng `""` → `400`. | Giữ nguyên. |
| `API3-TC07` | **`VALID`** | `name` chỉ có khoảng trắng `"   "` → `400`. | Giữ nguyên. |
| `API3-TC08` | **`VALID`** | Thiếu trường `name` → `400`. | Giữ nguyên. |
| `API3-TC09` | **`INCOMPLETE`** | Đúng biên dương `price = 1`, cần chấp nhận `[200, 201]`. | Chấp nhận `[200, 201]`. |
| `API3-TC10` | **`VALID`** | Biên không hợp lệ `price = 0` → `400` (FR-15 yêu cầu `price > 0`). | Giữ nguyên. |
| `API3-TC11` | **`VALID`** | `price` âm (`-50000`) → `400`. | Giữ nguyên. |
| `API3-TC12` | **`VALID`** | Thiếu `price` → `400`. | Giữ nguyên. |
| `API3-TC13` | **`VALID`** | `price` là chuỗi `"mot tram"` → `400`. | Giữ nguyên. |
| `API3-TC14` | **`VALID`** | `price: null` → `400`. | Giữ nguyên. |
| `API3-TC15` | **`INCOMPLETE`** | Cần chấp nhận `[200, 201]` và tên động `{{ts}}`. | Chấp nhận `[200, 201]`, tên động. |
| `API3-TC16` | **`VALID`** | `category_id: 999999` không tồn tại → `400` (FR-15: phải chọn từ danh sách có sẵn). | Giữ nguyên. |
| `API3-TC17` | **`VALID`** | Thiếu `category_id` → `400`. | Giữ nguyên. |
| `API3-TC18` | **`INCOMPLETE`** | Cần chấp nhận `[200, 201]` và tên động `{{ts}}`. | Chấp nhận `[200, 201]`. |
| `API3-TC19` | **`VALID`** | Chuỗi `POST → GET` xác minh side-effect (Slide 9) rất chuẩn. | Thực thi trong folder State & RBAC với sản phẩm tạm `{{crudProdId}}`. |
| `API3-TC20` | **`INVALID`** | **Phá dữ liệu mẫu (`id = 1`) & thiếu quy tắc cô lập FR-15:** AI gọi `PUT /api/products/1` làm hỏng seed data `iPhone 15 Pro Max` và không kiểm tra sản phẩm khác giữ nguyên! | Tạo sản phẩm tạm `{{crudProdId}}`, chụp snapshot sản phẩm #1 trước `PUT`, sửa `{{crudProdId}}`, khẳng định `{{crudProdId}}` đổi đúng VÀ sản phẩm #1 **không hề bị thay đổi**! |
| `API3-TC21` | **`INVALID`** | **Phá dữ liệu mẫu (`id = 1`):** AI gọi `DELETE /api/products/1` xóa mất sản phẩm mẫu của SUT, gây Ordering flake cho các lượt chạy sau! | Chỉ xóa sản phẩm tạm `{{crudProdId}}` vừa tạo, sau đó gọi `GET /api/products/{{crudProdId}}` khẳng định trả `404`. |
| `API3-TC22` | **`VALID`** | `PUT /api/products/999999` → `404`. | Giữ nguyên. |
| `API3-TC23` | **`VALID`** | `DELETE /api/products/999999` → `404`. | Giữ nguyên. |
| `API3-TC24` | **`VALID`** | Thiếu JWT trên `POST /api/products` → `401 Unauthorized` (`SEC-02`). | Giữ nguyên. |
| `API3-TC25` | **`VALID`** | JWT giả mạo trên `POST /api/products` → `401` (`SEC-02`). | Giữ nguyên (`[401, 403]`, ưu tiên `401`). |
| `API3-TC26` | **`INVALID`** | **Sai mã HTTP RBAC (`FR-12` / `SEC-03` / `API5:2023` / Slide 17 & 24):** User thường (`role="user"`) đã xác thực nhưng không có quyền Admin phải trả **`403 Forbidden`**, không phải `400`! | Sửa Expected Status thành **`403`**. |
| `API3-TC27` | **`INCOMPLETE`** | User thường gọi `PUT /api/products/:id` cần trỏ vào sản phẩm tạm `{{rbacProdId}}` để nếu SUT bị lỗi RBAC cũng không làm hỏng sản phẩm mẫu! | Tạo sản phẩm tạm `{{rbacProdId}}` trước khi test RBAC `PUT` (`403`). |
| `API3-TC28` | **`INCOMPLETE`** | Tương tự TC27, User thường gọi `DELETE` cần trỏ vào sản phẩm tạm `{{rbacProdId}}` (`403`). | Nhắm vào `{{rbacProdId}}` (`403`). |
| `API3-TC29` | **`INCOMPLETE`** | SQLi ở `name` cần khẳng định không `500` và gọi `GET /api/products` sau đó để xác nhận bảng `products` vẫn còn nguyên. | Chấp nhận `[200, 201, 400]` (không `500`), xác minh bảng `products` an toàn. |
| `API3-TC30` | **`VALID`** | Stored XSS trong `name` & `description` → `400` (hoặc không lưu raw `<script>`). | Giữ nguyên. |
| `API3-TC31` | **`VALID`** | `imageUrl: "javascript:alert(1)"` → `400` (`API7:2023` / XSS URI). | Giữ nguyên. |
| `API3-TC32` | **`INCOMPLETE`** | Cần dùng JSON Schema `ajv` kiểm tra `id` (`integer >= 1`) và chấp nhận `[200, 201]`. | Áp dụng `ajv` schema + tên động. |
| `API3-TC33` | **`VALID`** | Kiểm tra JSON Schema chi tiết sản phẩm `GET /api/products/:id` (`id`, `name`, `price`, `category_id`). | Giữ nguyên trong folder State & RBAC. |
| `API3-TC34` | **`INCOMPLETE`** | Chấp nhận `[200, 201]` và kiểm tra `Content-Type: application/json` trên mọi request. | Đã chuẩn hóa trên toàn bộ suite. |
| `API3-TC35` | **`VALID`** | Body rỗng `{}` → `400` với Error Contract Schema. | Giữ nguyên. |
| `API3-TC36` | **`INCOMPLETE`** | Chấp nhận `[200, 201]` và áp dụng ngưỡng latency `< 2000ms` cho toàn bộ suite. | Đã chuẩn hóa. |
