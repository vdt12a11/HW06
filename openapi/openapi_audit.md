# OpenAPI Specification Audit (`openapi/eshop_openapi.yaml`)

- **Người kiểm toán (Human Reviewer):** VĂN ĐỨC TUẤN (`23120397`)
- **Đối chiếu nguồn:** `eshop-sut/api_specification.md` & `eshop-sut/README.md`
- **Verdict ban đầu của bản AI nháp:** **`INCOMPLETE`** → **`VALID`** (sau khi sinh viên sửa)

## Kết quả Audit (Human Review)
| Mục kiểm toán | Phát hiện ở bản AI nháp | Verdict | Bản sinh viên đã sửa trong `eshop_openapi.yaml` |
| :--- | :--- | :---: | :--- |
| **Header định danh `X-Student-Id`** | AI chưa khai báo reusable header parameter `X-Student-Id` (`23120397`) và `X-Correlation-ID` trong `components.parameters`. | `INCOMPLETE` | Bổ sung `XStudentIdHeader` và `XCorrelationIdHeader` vào `components.parameters`. |
| **Các endpoint phụ trợ kiểm chứng Side-Effect** | AI chỉ khai báo 3 endpoint chính (`/api/register`, `/api/apply-coupon`, `/api/products`), thiếu các endpoint dùng trong chuỗi kiểm chứng state transition (`POST /api/login`, `GET /api/users/me`, `POST/DELETE /api/admin/coupons`). | `INCOMPLETE` | Bổ sung đầy đủ `/api/login`, `/api/users/me`, `/api/admin/coupons`, `/api/admin/coupons/{id}` vào `paths`. |
| **Ràng buộc `ErrorResponse`** | Thiếu ghi chú không được rò rỉ `stack` trace (`OWASP API8:2023`, Slide 22). | `INCOMPLETE` | Bổ sung `additionalProperties: false` / mô tả chuẩn hóa không rò rỉ stack trace. |
| **Schema 3 endpoint chính** | Khớp chính xác kiểu dữ liệu, required fields, mã status (`200/400/401/403/404/409`) theo `api_specification.md` và `README.md`. | `VALID` | Giữ nguyên và dùng làm chuẩn đối chiếu cho `ajv` trong Postman và đầu vào cho Agent Skill (Phase 6). |
