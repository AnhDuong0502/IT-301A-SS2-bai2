Phân tích lỗi
Với 7 đơn hàng và 3 đơn mỗi trang, phép chia nguyên 7 // 3 = 2. Tuy nhiên, thực tế cần 3 trang vì trang cuối còn 1 đơn hàng.

Công thức tính số trang làm tròn lên chỉ sử dụng phép toán số nguyên:

total_pages = (n_orders + size - 1) // size


Với trang 1, code cũ tính start = page * size = 1 * 3 = 3. Trong khi đó, đơn mới nhất nằm ở vị trí index 0 trong danh sách newest_first. Vì vậy, công thức cũ khiến chương trình bỏ qua 3 đơn hàng mới nhất.

Công thức đúng là start = (page - 1) * size.

Khi đó:
- Trang 1: start = 0.
- Trang 2: start = 3.
- Trang 3: start = 6.
Trang 0 vẫn hiển thị ba đơn vì chương trình không kiểm tra số trang hợp lệ trước khi lấy dữ liệu. Khi page = 0, start = 0 nên chương trình lấy ba phần tử đầu tiên. Cần kiểm tra page < 1 hoặc size