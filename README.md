# Toolshop Automation – Nhóm HHK

[![CI](https://github.com/LuuThiAnhHuyen/toolshop-automation-nhomHHK/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/LuuThiAnhHuyen/toolshop-automation-nhomHHK/actions/workflows/ci.yml)

Bộ kiểm thử tự động cho Toolshop, sử dụng Python, pytest và Playwright.

## Chạy kiểm thử

Sao chép file cấu hình mẫu, sau đó cài thư viện và trình duyệt Playwright:

```bash
cp .env.example .env
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install
pytest -v
```

Chạy riêng feature BDD:

```bash
pytest tests/bdd -v
```

## Kết quả CI

[Lượt CI trên main sau khi merge PR #12](https://github.com/LuuThiAnhHuyen/toolshop-automation-nhomHHK/actions/runs/45337303926) đã thành công trên Chromium, Firefox và WebKit.

![CI xanh trên main với ba trình duyệt](docs/screenshots/ci-green.png)

## Trace Viewer

![Trace Viewer hiển thị bước kiểm thử bị lỗi](docs/screenshots/trace-viewer.png)

Ảnh Trace Viewer minh họa một lần chạy local với `BASE_URL=https://example.com` để tạo lỗi cấu hình có kiểm soát. Bước chờ phản hồi danh sách sản phẩm bị timeout; đây không phải lỗi của lượt CI xanh phía trên.

## Nghiệm thu Sprint 2B

1. Mở Actions và trình bày lượt chạy trên `main` xanh đủ ba trình duyệt.
2. Mở README để xem badge CI và hai ảnh minh chứng.
3. Trưởng nhóm kiểm tra luật bảo vệ `main`: yêu cầu một approval và ba required status checks `test (chromium)`, `test (firefox)`, `test (webkit)`.
4. Chạy `pytest tests/bdd -v` để trình bày kết quả Scenario Outline.

Không commit `.env`, `.venv/`, `__pycache__/`, `test-results/` hoặc `report*.html`; chỉ lưu ảnh minh chứng trong `docs/screenshots/`.

## Sprint 3 và phân công

| Thành viên | Đóng góp trên các nhánh đã có trong lịch sử nhóm |
|---|---|
| Huyền | UI danh mục và xác thực, cấu hình CI ba trình duyệt, job BUGGY và tổng hợp báo cáo lỗi. |
| Hạnh | Test API, mô phỏng phản hồi mạng và kịch bản BDD giỏ hàng. |
| Khôi | Test giỏ hàng, tài khoản và liên hệ, ảnh minh chứng CI và Trace Viewer. |

[Báo cáo 5 lỗi BUGGY và ảnh bằng chứng](docs/BUG_REPORT.md) · [Lượt chạy đối chứng cho báo cáo](https://github.com/LuuThiAnhHuyen/toolshop-automation-nhomHHK/actions/runs/46580444006)

Trong lượt chạy làm bằng chứng, BUGGY có **9 failed, 24 passed**. Hai test tài khoản và hai trường hợp lọc theo danh mục cha cần xác minh thêm. Báo cáo ghi nhận 5 hành vi riêng biệt. Các số liệu này thuộc phiên bản trước khi bổ sung test AI dưới đây.

### Chạy trên Windows bằng CMD

Tại thư mục gốc, tạo môi trường và cài phụ thuộc. Các lệnh dùng Python 3.12 như CI.

```cmd
py -3.12 -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m playwright install chromium
```

**PROD** — chạy trên bản thực hành chuẩn.

```cmd
set "BASE_URL=https://practicesoftwaretesting.com"
set "API_URL=https://api.practicesoftwaretesting.com"
set "ROUTE_PREFIX="
python -m pytest --browser chromium -n 2
```

Dùng file cấu hình mẫu của repo nếu cần tạo `.env`. Với PROD, giá trị `ROUTE_PREFIX` trong file này phải để trống.

**BUGGY** — chạy cùng bộ test, đổi cả URL giao diện, API và tiền tố đường dẫn.

```cmd
set "BASE_URL=https://with-bugs.practicesoftwaretesting.com"
set "API_URL=https://api-with-bugs.practicesoftwaretesting.com"
set "ROUTE_PREFIX=/#"
python -m pytest --browser chromium -n 2 --tracing retain-on-failure --screenshot only-on-failure --html=report.html --self-contained-html
```

CI dùng Docker có dữ liệu seed riêng với UI ở cổng 4200 và API ở 8091. Job BUGGY chọn `SPRINT=sprint5-with-bugs` và `ROUTE_PREFIX=/#`. Report, trace và ảnh lỗi nằm trong artifact `report-buggy-chromium`. Ba job PROD chạy Chromium, Firefox và WebKit.

### Bảng test case

Mỗi dòng dưới đây là một test hoặc một nhóm tham số của cùng test. Tên file trỏ tới implementation để chạy và đối chiếu.

| File trong tests | Tình huống | Kết quả được kiểm tra |
|---|---|---|
| ui/test_smoke.py | Tìm pliers | Có kết quả, mọi tên chứa pliers. |
| ui/test_smoke.py | Thêm 3 Claw Hammer | Badge giỏ bằng 3. |
| ui/test_smoke.py | Sai thông tin đăng nhập | Hiện lỗi và vẫn ở trang đăng nhập. |
| ui/test_smoke.py | Gửi form liên hệ trống | Hiện lỗi bắt buộc của chủ đề và nội dung. |
| ui/test_catalog_auth.py | Tìm kiếm, sắp xếp giá tăng/giảm | Kết quả phù hợp, giá theo thứ tự đã chọn. |
| ui/test_catalog_auth.py | Chi tiết sản phẩm, thêm vào giỏ | Tên đúng, giá dương, badge cập nhật. |
| ui/test_catalog_auth.py | Đăng nhập sai, lọc Hand Tools/Power Tools | Hiển thị lỗi đăng nhập; khi lọc, mục đã chọn được đánh dấu và danh sách có sản phẩm. |
| ui/test_cart_account.py | Thêm 2 sản phẩm, xóa một dòng hàng | Badge đúng số lượng; mặt hàng đã xóa biến mất. |
| ui/test_cart_account.py | Tài khoản đã đăng nhập, liên hệ hợp lệ | Có tiêu đề và điều hướng hồ sơ; gửi liên hệ có xác nhận. |
| ui/test_network.py | Chặn ảnh, danh sách rỗng, API lỗi 500 | Trang vẫn hiển thị sản phẩm khi chặn ảnh; báo rỗng khi danh sách trống; ô tìm kiếm dùng được khi API lỗi. |
| ui/test_network.py | Mở tài khoản bằng phiên lưu sẵn | Có tiêu đề My account và tên người dùng trên menu. |
| api/test_api.py | Trạng thái API, phân trang | HTTP 200, đúng tên ứng dụng, cấu trúc trang và các trường sản phẩm. |
| api/test_api.py | Tìm pliers, hammer, saw, wrench | Danh sách khác rỗng và tên phù hợp từng từ khóa. |
| api/test_api.py | Truy cập hồ sơ thiếu token, ID sản phẩm không tồn tại | HTTP 401 hoặc 404 tương ứng. |
| api/test_api.py | Đăng ký thiếu dữ liệu, xem hồ sơ có token, đăng ký thành công | HTTP 422 và lỗi trường; hồ sơ đúng email; HTTP 201 và response không có khóa password. |
| bdd/test_cart.py | Claw Hammer × 2, Bolt Cutters × 3 | Đúng sản phẩm và tổng bằng đơn giá nhân số lượng. |
| api/test_product_detail_api.py | Mở chi tiết theo ID lấy từ danh mục | HTTP 200, ID, tên và giá khớp sản phẩm được chọn. |

### Sử dụng AI

Yêu cầu cho AI: viết một test API kiểm tra chi tiết sản phẩm bằng fixture `api` của nhóm. Hai phiên bản của `tests/api/test_product_detail_api.py` được lưu theo thứ tự để có thể xem phần thay đổi bằng Git.

| AI viết ở bản đầu | Điểm cần sửa | Thay đổi sau khi soát |
|---|---|---|
| Lấy sản phẩm đầu trang 1 rồi gọi API chi tiết. | Truy cập ngay phần tử đầu khiến danh mục rỗng báo IndexError, khó chẩn đoán. | Kiểm tra HTTP của danh mục và có dữ liệu trước khi lấy ID. |
| Chỉ kiểm tra HTTP 200 của chi tiết. | API trả nhầm sản phẩm hoặc sai giá vẫn có thể xanh. | So sánh cả ID, tên và giá của chi tiết với đúng dòng danh mục. |

Chạy riêng với `python -m pytest tests/api/test_product_detail_api.py -v`. Xem lịch sử hai phiên bản bằng `git log -p -- tests/api/test_product_detail_api.py`.
