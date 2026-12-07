# API 3 — Extended Test Cases (Human-Authored)
## Endpoint: `POST /api/products` *(+ CRUD `GET/PUT/DELETE /api/products/:id`)* (`FR-15` & `FR-12` — Pool C)

- **Tác giả:** VĂN ĐỨC TUẤN (`23120397`)
- **Số lượng bổ sung:** **6 test cases** (`API3-EXT-01` → `API3-EXT-06`, vượt chuẩn tối thiểu $\ge 5$ TCs).
- **Tổng số test cases cho API 3 sau khi mở rộng:** $36 + 6 = \mathbf{42\text{ test cases}}$.

---

## Danh Sách 6 Test Cases Tự Mở Rộng & Phân Tích Nguyên Nhân AI Bỏ Sót

| TC ID | Tên Test Case | Trục / Chuẩn | Kịch bản & Dữ liệu đầu vào | Expected Result | Tại sao AI bỏ sót? (Root Cause Analysis) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`API3-EXT-01`** | **Double-Delete Idempotency Check (`DELETE` lặp 2 lần)** | State Transition + Reliability / Idempotency (Slide 19) | 1. Xóa sản phẩm tạm `DELETE /api/products/{{crudProdId}}` lần 1 → `200`.<br>2. Gửi tiếp `DELETE /api/products/{{crudProdId}}` lần 2 trên cùng ID đã xóa. | Lần 2 phải trả về **`404 Not Found`** (không trả `200` giả mạo xóa thành công và không crash `500`). | **Model Limitation:** AI chỉ kiểm tra xóa ID không tồn tại tĩnh (`999999` ở `TC23`) mà không kiểm tra kịch bản xóa lặp (retry / double-click) trên đúng tài nguyên vừa bị xóa. |
| **`API3-EXT-02`** | **Validation Parity trên `PUT /api/products/:id` (`price <= 0` & `name` rỗng)** | Domain Validation Parity across CRUD | Gửi `PUT /api/products/{{crudProdId}}` với `{"name":"","price":-999,"category_id":1}` (dữ liệu bất hợp lệ). | Bắt buộc từ chối **`400 Bad Request`** giống như `POST /api/products` — không cho phép cập nhật sản phẩm thành giá âm hoặc tên rỗng! | **Prompt / Endpoint Focus Bias:** AI tập trung 100% các ca Domain Partition vào `POST /api/products` mà quên mất lập trình viên thường bỏ quên validation khi viết handler `PUT /api/products/:id`. |
| **`API3-EXT-03`** | **Mass Assignment `id: 1` Override trên `POST /api/products`** | Security (`API3:2023` BOPLA) | Gửi `POST /api/products` có chèn `"id": 1` trong body: `{"id":1,"name":"Hijack","price":1000,"category_id":1}`, sau đó `GET /api/products/1`. | Phải bỏ qua `"id": 1` (tự sinh ID mới), tuyệt đối **không ghi đè** sản phẩm mẫu `#1` (`iPhone 15 Pro Max`). | **Model Limitation:** AI không kiểm tra tấn công ghi đè khóa chính (`id` injection) khi tạo mới tài nguyên kèm bước đọc lại `GET /api/products/1`. |
| **`API3-EXT-04`** | **Zero-Width Space (`\u200B`) trong tên sản phẩm `name`** | Domain Edge Case | Gửi `POST /api/products` với `{"name":"\u200B\u200B\u200B","price":100000,"category_id":1}`. | Từ chối với **`400 Bad Request`** vì tên rỗng về mặt hiển thị. | **Model Limitation:** AI chỉ sinh khoảng trắng ASCII `"   "`, bỏ qua ký tự Unicode vô hình `U+200B` vượt mặt `.trim()`. |
| **`API3-EXT-05`** | **Malformed JSON Body & Express Stack-Trace Leakage (`API8:2023`)** | Security (`API8:2023`) + NFR 8 (Slide 22) | Gửi `POST /api/products` với `Content-Type: application/json` và raw body lỗi cú pháp `{"name": "Broken", "price": `. | Trả `400 Bad Request` dạng JSON, không chứa HTML stack trace hay `node_modules`. | **Spec Limitation:** Đặc tả chỉ mô tả payload JSON hợp lệ; AI bỏ qua kiểm thử lỗi parser ở tầng Express middleware. |
| **`API3-EXT-06`** | **Unsupported `Content-Type: text/plain` trên `POST /api/products`** | Contract / Protocol | Gửi `POST /api/products` với `Content-Type: text/plain` và raw body JSON hợp lệ. | Trả `400` hoặc `415`, tuyệt đối không crash `500 Internal Server Error`. | **Model Limitation:** AI mặc định mọi request đều có `Content-Type: application/json`. |
