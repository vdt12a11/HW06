# Báo Cáo Tích Hợp CI/CD (GitHub Actions + Newman) — HW06

- **Sinh viên:** VĂN ĐỨC TUẤN (`23120397`)
- **Workflow File:** [`.github/workflows/api-tests.yml`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/.github/workflows/api-tests.yml)
- **CI Test Collection:** [`postman/EShop_HW06_CI_Gate.json`](file:///d:/Học%20Tập/Kiem%20thu%20phan%20mem/HW06/postman/EShop_HW06_CI_Gate.json)
- **Môi trường Runner:** GitHub-hosted `ubuntu-latest` + Node.js 20 + EShop Backend (`http://localhost:3000`)

---

## 1. Kiến Trúc Pipeline 5 Tầng (Theo Seminar T07 Slide 5–11)

```text
Trigger (push / PR) ──► Build (npm ci + clone EShop) ──► Readiness Poll (no fixed sleep)
        ──► Test Gate (Newman + X-Student-Id: 23120397) ──► Report Artifact (if: always()) ──► Merge Gate
```

1. **Trigger:** Tự động kích hoạt trên mọi `push` và `pull_request` vào nhánh `main`, hỗ trợ chạy tay qua `workflow_dispatch`.
2. **Build & SUT Bootstrap:** Cài đặt `newman` + `newman-reporter-htmlextra` qua `npm ci` (cache npm); clone `https://github.com/ttbhanh/eshop-sut`, cài phụ thuộc backend và khởi chạy `node server.js` ở nền.
3. **Readiness Polling (Chống Timing Flake — Seminar T07 Slide 14):** Dùng vòng lặp `curl -sf http://localhost:3000/api/products` kiểm tra sẵn sàng tối đa 30 giây thay vì `sleep` cứng.
4. **Test Execution (API Gate):** Chạy `newman run postman/EShop_HW06_CI_Gate.json` kiểm tra 3 API (`FR-01`, `FR-09`, `FR-15`) kèm header `X-Student-Id: 23120397`, 6 tầng assertion và latency `< 2000ms`.
5. **Report Artifact (`if: always()`):** Luôn đính kèm `reports/ci-newman-report.html` và `eshop-server.log` bằng `actions/upload-artifact@v4` dù pipeline **PASS** hay **FAIL**, giúp debug hậu kỳ (Postmortem).

---

## 2. Kết Quả 2 Sample Commits (All-Passing vs. 1 Failing Test Case)

| Sample Commit | Trạng thái Pipeline | Mô tả kịch bản | Commit Link & GitHub Actions Run | Screenshot |
| :--- | :---: | :--- | :--- | :--- |
| **Sample Commit A (Green — All Passing)** | **PASS (9/9 requests, 13/13 assertions, 21s)** | Chạy `EShop_HW06_CI_Gate.json` trên các luồng hoạt động ổn định của cả 3 API (`FR-01` register + login, `FR-09` `BIGBUY`/`EXPIRED`/`NOTEXIST99`, `FR-15` create/get/delete). Có artifact `hw06-newman-ci-report`. | Commit: [`e29c1ac`](https://github.com/vdt12a11/HW06/commit/e29c1ac828511aa2c2f992d8a83ffbea4a4f9d15)<br>Actions Run #1: `https://github.com/vdt12a11/HW06/actions/runs/47787532867` | [`screenshots/ci_pass_run.png`](screenshots/ci_pass_run.png) |
| **Sample Commit B (Red — 1 Test Case Failing)** | **FAIL (13/14 passed, 1 assertion failed, 22s)** | Bổ sung đúng 1 test case hồi quy RBAC (`CI-10`: user thường gọi `POST /api/products` phải trả `403`, thực tế SUT trả `200` — `BUG-API3-01`) khiến CI Gate chuyển đỏ (`exit code 1`), chặn merge đúng chuẩn CI. | Commit: [`e5d7d68`](https://github.com/vdt12a11/HW06/commit/e5d7d68674464c8542014c2d3de6db74dfb41a56)<br>Actions Run #2: `https://github.com/vdt12a11/HW06/actions/runs/47787709967` | [`screenshots/ci_fail_run.png`](screenshots/ci_fail_run.png) |

---

## 3. Phân Loại Rủi Ro Flaky & Nhận Xét Phản Biện (Seminar T07 Slide 14 & 21)

- **Timing Flake:** Đã phòng ngừa bằng vòng lặp kiểm tra health-check `curl` thay vì `sleep` cố định.
- **Ordering Flake:** Đã phòng ngừa bằng email động `ci_user_${Date.now()}@eshop.com` ở `CI-01` và bước dọn dẹp `DELETE /api/products/{{ciProductId}}` ở `CI-09`.
- **Environment Flake:** Đã cố định `node-version: 20` và `npm ci` từ `package-lock.json`.
- **Nguyên tắc *"Green ≠ Correct"* (Seminar T07 Slide 21):** Pipeline xanh ở Commit A chỉ chứng minh 9 luồng smoke gate đã qua; toàn bộ 18 lỗi nghiêm trọng của EShop SUT (như thiếu RBAC, sai công thức giảm giá `percent`, lộ `password` ở `/users/me`) vẫn tồn tại cho đến khi đưa các ca kiểm thử hồi quy tương ứng vào cổng CI như ở Commit B.
