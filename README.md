# Báo Cáo Bài Tập 06 (HW06) — API Testing

- **Họ và tên sinh viên:** VĂN ĐỨC TUẤN
- **MSSV (`StudentID`):** `23120397`
- **Lớp / Khóa:** Kiểm thử phần mềm - CQ2023/3
- **Hệ thống kiểm thử (SUT):** EShop System (`https://github.com/ttbhanh/eshop-sut`, Base URL: `http://localhost:3000`)
- **Công cụ kiểm thử:** Postman + Newman (`newman-reporter-htmlextra`) + GitHub Actions CI/CD
- **Header định danh bắt buộc:** `X-Student-Id: 23120397` *(tiêm tự động qua Pre-request Script)*

---

## 1. Danh Sách 3 API Đã Chọn (Pools A, B, C — Không Trùng Lặp Nhóm)

| Pool | Feature | Endpoint chính | Trọng tâm kiểm thử |
| :---: | :--- | :--- | :--- |
| **Pool A** | **FR-01: Account Registration** | `POST /api/register` | Domain partitions (`name`, `email`, `password` mạnh), State transition (đăng ký → đăng nhập / trùng email), Security (`SEC-01`, `SEC-04`, `SEC-05`, `API3:2023` Mass Assignment `role`), Schema validation |
| **Pool B** | **FR-09: Discount Coupons** | `POST /api/apply-coupon` | 5 điều kiện C1–C5 (`is_active`, `expired_at`, `min_order_amount`, JWT `SEC-02`, `max_uses_per_user`), công thức `percent`/`fixed`, Security (`API1:2023` BOLA `user_id`, SQLi, giá trị âm), Schema validation |
| **Pool C** | **FR-15: Admin Product Management** | `POST /api/products` *(+ vòng đời `GET/PUT/DELETE`)* | Domain partitions (`name` $\le 255$, `price > 0`, `category_id`), State transition CRUD, Security (`FR-12`, `SEC-02`, `SEC-03`, `API5:2023` RBAC/BFLA, `API7:2023` SSRF), Schema validation |

---

## 2. Self-Assessment Table (Bảng Tự Đánh Giá — Mục 15)

| No. | Criteria | Grade | Self-Assessed Grade |
| :---: | :--- | :---: | :---: |
| **1** | API 1 (`FR-01: POST /api/register`) — full pipeline (generate + audit + extend + execute + bugs) | 30 | *(Đang thực hiện)* |
| **2** | API 2 (`FR-09: POST /api/apply-coupon`) — full pipeline (same criteria) | 30 | *(Đang thực hiện)* |
| **3** | API 3 (`FR-15: POST /api/products` CRUD) — full pipeline (same criteria) | 30 | *(Đang thực hiện)* |
| **4** | Agent Skills (AI-driven API test generator) | 10 | *(Đang thực hiện)* |
| | **Total** | **100** | *(Đang cập nhật)* |

---

## 3. Test Summary Report (Báo Cáo Tổng Hợp Kiểm Thử — Mục 14)

| Metric | Giá trị (Count) | Ghi chú |
| :--- | :---: | :--- |
| **Number of APIs** | **3** | Pool A (`FR-01`), Pool B (`FR-09`), Pool C (`FR-15`) |
| **Test Cases Generated (AI)** | *(Pending)* | Mục tiêu $\ge 35$ / API ($\ge 105$ tổng) |
| **Test Cases Added (Human Extend)** | *(Pending)* | Mục tiêu $\ge 5$ / API ($\ge 15$ tổng) |
| **Test Cases Executed** | *(Pending)* | Chạy qua Postman + Newman trên `http://localhost:3000` |
| **Test Cases Passed** | *(Pending)* | — |
| **Test Cases Failed** | *(Pending)* | Chỉ bao gồm lỗi thật của SUT (Genuine SUT Bugs) |
| **Number of Genuine Bugs** | *(Pending)* | Ghi nhận trong `Bug_Report.md` và GitHub Issues kèm screenshot |

---

## 4. Hướng Dẫn Chạy Nhanh (Quick Start)

```bash
# 1. Cài đặt thư viện phụ thuộc (newman, htmlextra, xlsx)
npm install

# 2. Đảm bảo EShop Backend đang chạy tại http://localhost:3000
# (Chạy trong thư mục Eshop/eshop-sut/backend: npm start)

# 3. Chạy toàn bộ API Test Suite và xuất Newman HTML Report
npm test

# 4. Chạy riêng từng API (Data-driven)
npm run test:api1
npm run test:api2
npm run test:api3
```
