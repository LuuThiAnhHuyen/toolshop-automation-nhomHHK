# Báo cáo lỗi Toolshop Sprint 3 — Nhóm HHK

PR #13, commit `bac5964`, Chromium, Docker `sprint5-with-bugs`, giao diện `http://localhost:4200/#/`, API `http://localhost:8091`. Cùng lượt CI, ba job PROD đạt. BUGGY chạy 33 test trong 90,19 giây, gồm 24 đạt và 9 thất bại. Năm mục dưới ghi nhận năm hành vi riêng biệt từ report, trace và ảnh của lượt chạy này.

[Job BUGGY](https://github.com/LuuThiAnhHuyen/toolshop-automation-nhomHHK/actions/runs/46580444006/job/142413342265?pr=13) · [Job PROD Chromium cùng lượt](https://github.com/LuuThiAnhHuyen/toolshop-automation-nhomHHK/actions/runs/46580444006/job/142413342639?pr=13)

## HHK-01 — Tìm wrench trả về cả tua vít và cưa

1. Gửi `GET /products/search?q=wrench` tới API.
2. Đọc các trường `name` trong mảng `data` của phản hồi.

**Mong đợi.** Kết quả phù hợp với từ khóa. Theo test case, tên từng sản phẩm phải chứa “wrench”.

**Thực tế.** API trả HTTP 200 và bốn tên: Adjustable Wrench, Angled Spanner, Phillips Screwdriver, Circular Saw. Ngay cả khi chấp nhận “spanner” là từ đồng nghĩa, tua vít và cưa vẫn sai loại.

**Test phát hiện.** `tests/api/test_api.py::test_api_search_products_from_json[wrench]`

![Tên bốn sản phẩm trích từ response trong network trace](screenshots/01-search.png)

## HHK-02 — Phản hồi đăng ký chứa trường password

1. Dùng helper `register_user` trong `conftest.py` để đăng ký tài khoản kiểm thử mới với email riêng và mật khẩu hợp lệ. Helper dùng định dạng địa chỉ tương ứng với phiên bản API.
2. Ở phản hồi đăng ký thành công của `POST /users/register`, kiểm tra danh sách khóa JSON.

**Mong đợi.** HTTP 201 và thông tin tài khoản trả về không chứa trường `password`.

**Thực tế.** HTTP 201 nhưng JSON có trường `password`. Kết luận giới hạn ở việc API trả về trường này. Ảnh chỉ hiển thị tên khóa và đã lược bỏ các giá trị.

**Test phát hiện.** `tests/api/test_api.py::test_api_register_does_not_expose_password`

![Các khóa trong phản hồi đăng ký thành công, trích từ network trace](screenshots/02-register.png)

## HHK-03 — Tổng giỏ hàng thiếu 0,01 USD khi mua ba Bolt Cutters

1. Từ trang chủ, tìm `bolt` và mở Bolt Cutters.
2. Ghi nhận đơn giá 48,41 USD. Chọn số lượng 3 và thêm vào giỏ trống.
3. Mở giỏ và so sánh tổng tiền với đơn giá nhân số lượng.

**Mong đợi.** 48,41 × 3 = **145,23 USD**.

**Thực tế.** Giỏ hiển thị 3 sản phẩm với đơn giá 48,41 USD nhưng tổng là **145,22 USD**.

**Test phát hiện.** `tests/bdd/test_cart.py::test_search_add_to_cart_and_verify_total[bolt-Bolt Cutters-3]`

![Ảnh gốc của Playwright với đơn giá, số lượng và tổng giỏ](screenshots/03-bolt-cutters.png)

## HHK-04 — Bấm xóa nhưng Claw Hammer vẫn còn trong giỏ

1. Mở Claw Hammer từ trang chủ, thêm một sản phẩm vào giỏ trống.
2. Mở giỏ, kiểm tra có đúng một dòng Claw Hammer.
3. Bấm nút xóa trên chính dòng này và kiểm tra lại danh sách.

**Mong đợi.** Số dòng Claw Hammer giảm từ 1 xuống 0.

**Thực tế.** Sau thao tác xóa, assertion chờ 15 giây vẫn đếm được 1 dòng. Ảnh khi test thất bại còn hiển thị Claw Hammer, số lượng 1 và tổng 11,48 USD.

**Test phát hiện.** `tests/ui/test_cart_account.py::test_cart_remove_product_removes_cart_line[chromium]`

![Ảnh gốc của giỏ hàng sau thao tác xóa](screenshots/04-remove-claw-hammer.png)

## HHK-05 — Danh sách trống nhưng trang chủ thiếu thông báo cho người dùng

1. Chạy test bên dưới để Playwright chặn yêu cầu lấy danh sách sản phẩm và trả HTTP 200 với `data: []`, `total: 0`.
2. Mở trang chủ trong phiên đã cấu hình phản hồi trên.
3. Quan sát vùng danh sách và kiểm tra thông báo dành cho trường hợp không có sản phẩm.

**Mong đợi.** Trang hiển thị “There are no products found.” khi danh sách trống.

**Thực tế.** Network trace xác nhận trang nhận phản hồi rỗng đã cấu hình. Snapshot giao diện có bộ lọc và phân trang nhưng thiếu thông báo trên. Test chờ 15 giây vẫn không thấy phần tử `no-results`. Đây là trường hợp UI xử lý dữ liệu giả lập có chủ đích.

**Test phát hiện.** `tests/ui/test_network.py::test_ui_home_with_empty_product_list_shows_no_results[chromium]`

![Ảnh gốc của trang chủ khi API trả về danh sách trống](screenshots/05-empty-list.png)

## Phân loại bốn test đỏ còn lại

| Test hoặc nhóm test | Quan sát | Kết luận trong lượt này |
|---|---|---|
| Hai trường hợp lọc Hand Tools và Power Tools | Test tìm checkbox theo tên nhóm. Snapshot thể hiện tên nhóm dưới dạng chữ và các mục con mới có checkbox. | Cần xác minh yêu cầu về lọc theo nhóm cha trước khi quy lỗi cho ứng dụng. |
| Hai test trang tài khoản dùng chung fixture đăng nhập | Cùng mong đợi tiêu đề My account, cùng nhận trang Login khi mở tài khoản bằng trạng thái phiên đã lưu. | Cần kiểm tra việc lưu và khôi phục phiên trên BUGGY. Chưa tính thành lỗi nghiệp vụ. |

Ảnh HHK-01 và HHK-02 trình bày dữ liệu trích từ network trace của hai test API. Ba ảnh còn lại là ảnh Playwright chụp trực tiếp khi các test giao diện thất bại.
