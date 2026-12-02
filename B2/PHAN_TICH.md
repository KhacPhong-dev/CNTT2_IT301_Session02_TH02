# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không nhập | Từng đầu sách kèm STT, cuối bảng in tổng đầu sách, số cuốn, trị giá | Kho rỗng: `Kho sách đang trống.` |
| 2 | Mã sách (`str`); có sẵn thì nhập số thêm, mã mới nhập tên, giá, số lượng (`int > 0`) | Mã cũ: cộng tồn và in tồn mới. Mã mới: thêm cuối kho, in tổng đầu sách | Mã/tên trống, giá hoặc số lượng `<= 0` hay chữ/lẻ: giữ nguyên kho, in `Lỗi: ...` |
| 3 | Mã sách (`str`), số lượng bán (`int > 0`) | Trừ tồn (bán hết thì còn 0) và in số cuốn còn lại | Mã không có, số lượng sai, bán vượt tồn: giữ nguyên kho, in `Lỗi: ...` |
| 4 | Không nhập | Tối đa 3 sách tồn cao nhất giảm dần (bằng nhau giữ thứ tự kho) | Kho rỗng: `Kho sách đang trống.` |
| Menu | Số 1-5 (`str`) | Chạy mục 1-4 rồi lặp lại; chọn 5 đóng sổ kho và dừng | Nhập ngoài 1-5, chữ, Enter trống: báo không hợp lệ và hỏi lại |

## 2. Luồng chương trình

1. Gọi `make_books()` lấy bản sao 5 đầu sách mẫu vào `books`.
2. Lặp `while True`: hiện menu và đọc `lua_chon`.
   - `1`: Rỗng thì báo trống; có sách thì in từng dòng và gọi `stock_summary` in tổng kết.
   - `2`: Nhập mã rồi gọi `find_book`. Có sẵn thì hỏi số nhập thêm gọi `add_stock`; chưa có thì hỏi tên, giá, số lượng gọi `add_book` (bọc `try...except ValueError`).
   - `3`: Nhập mã và số bán, gọi `sell_book` trong `try...except ValueError` để trừ tồn hoặc in lỗi.
   - `4`: Rỗng thì báo trống; có sách thì in kết quả từ `top_stock(books, 3)`.
   - `5`: In câu tạm biệt rồi `break`. Nhập khác `1-5` thì nhắc nhập lại.

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

Không dùng `books.sort()` vì nó sắp xếp trực tiếp làm đảo lộn thứ tự gốc của kho `books` (ảnh hưởng lúc xem kho ở mục 1 và thứ tự ưu tiên ban đầu).

Em dùng `sorted(books, key=..., reverse=True)[:k]` để tạo list mới đã xếp giảm dần, giữ nguyên thứ tự cho các sách bằng tồn (`FB002` vẫn đứng trước `FB004`) và không sửa `books`. Do `sorted()` tạo một list tạm gồm `n` phần tử trước khi cắt lấy 3 nên bộ nhớ phụ là `O(n)`.

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho sách | `O(n)` | Duyệt `n` đầu sách để in và cộng số cuốn, trị giá. |
| 2. Nhập sách | `O(n)` | Phải dò tối đa `n` đầu sách kiểm tra mã đã có chưa trước khi cộng tồn / `append`. |
| 3. Bán sách | `O(n)` | Dò tìm mã sách trong `n` phần tử mất `O(n)`, trừ tồn mất `O(1)`. |
| 4. Top 3 tồn nhiều nhất | `O(n log n)` | `sorted()` xếp `n` đầu sách mất `O(n log n)`, cắt lấy 3 dòng đầu mất `O(1)`. |
