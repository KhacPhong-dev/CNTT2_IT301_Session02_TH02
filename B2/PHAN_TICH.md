# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không nhập từ bàn phím (nhận `books: list` hiện có) | Từng dòng `<stt>. <mã> \| <tên sách> \| tồn <số cuốn> \| <giá>đ`, cuối cùng là `Tổng: <a> đầu sách, <b> cuốn, trị giá <c>` | Nếu `books` rỗng thì in `Kho sách đang trống.` |
| 2 | Mã sách (`str`). Nếu mã đã có: số lượng nhập thêm (`str` -> `int > 0`). Nếu mã mới: tên sách (`str`), giá bán (`str` -> `int > 0`), số lượng nhập (`str` -> `int > 0`) | Mã đã có: in `Mã đã có: <tên> (tồn <cũ>).`, cộng dồn và in `Đã cộng thêm sách. Tồn mới: <mới>.`. Mã mới: chuẩn hóa mã in hoa, thêm vào cuối kho và in `Đã thêm sách mới <MÃ>. Kho có <n> đầu sách.` | Kho giữ nguyên, in `Lỗi: <thông báo>` với các trường hợp: `Mã sách không được để trống`, `Mã sách <MÃ> đã có trong kho`, `Tên sách không được để trống`, `Giá bán phải là số nguyên dương`, `Số lượng phải là số nguyên dương` (khi nhập `0`, âm `-2`, số thực `2.5`, chữ `abc` hoặc bỏ trống) |
| 3 | Mã sách (`str`), số lượng bán (`str` -> `int > 0`) | Trừ số cuốn tồn của đầu sách (bán đúng bằng số tồn thì còn `0` cuốn) và in `Đã bán. <tên sách> còn <tồn mới> cuốn.` | Kho giữ nguyên, in `Lỗi: Mã sách <MÃ> không có trong kho`, `Lỗi: Số lượng phải là số nguyên dương`, hoặc `Lỗi: Không đủ sách: còn <n> cuốn` (khi bán vượt số tồn) |
| 4 | Không nhập từ bàn phím (nhận `books: list`, lấy top `3`) | In `Top 3 sách tồn nhiều nhất:` kèm tối đa 3 dòng đánh số thứ tự giảm dần theo tồn kho (bằng nhau giữ nguyên thứ tự trong kho; kho ít hơn 3 đầu sách thì in hết số đang có) | Nếu `books` rỗng thì in `Kho sách đang trống.` |
| Menu | Lựa chọn chức năng (`str`) | Từ `1` đến `4` thực hiện chức năng tương ứng rồi lặp lại menu; chọn `5` in `Đã đóng sổ kho. Hẹn gặp lại!` và dừng | Nhập sai (`x`, ngoài khoảng `1-5`, số thập phân, Enter rỗng): in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại, không dừng chương trình |

## 2. Luồng chương trình

Các bước hoạt động của chương trình:

```text
Bước 1: Khởi tạo danh sách kho sách books = make_books() (bản sao 5 đầu sách mẫu).
Bước 2: Vòng lặp chính (while True):
    2.1. Hiển thị menu chính (show_menu) và đọc lựa chọn choice (cắt khoảng trắng 2 đầu).
    2.2. Rẽ nhánh theo choice:
        - Nếu choice == "1" (Xem kho sách):
            + Nếu books rỗng -> in "Kho sách đang trống."
            + Ngược lại -> in lần lượt từng đầu sách có đánh số thứ tự 1..n, gọi stock_summary(books)
              tính tổng đầu sách, tổng số cuốn, tổng trị giá rồi in dòng tổng kết.
        - Nếu choice == "2" (Nhập sách):
            + Hỏi mã sách code, gọi book = find_book(books, code).
            + Nếu book khác None (mã đã có trong kho):
                * In tên sách và số tồn hiện tại, hỏi số lượng nhập thêm.
                * Gọi add_stock(book, qty_text) trong try...except ValueError:
                  hợp lệ thì cộng dồn và in tồn mới; lỗi thì in "Lỗi: <thông báo>".
            + Nếu book là None (mã mới):
                * Hỏi tiếp tên sách, giá bán, số lượng nhập.
                * Gọi add_book(books, code, title, price_text, qty_text) trong try...except ValueError:
                  kiểm tra mã rỗng, trùng mã, tên rỗng, giá > 0, số lượng > 0; hợp lệ thì append vào
                  cuối books và in kết quả, lỗi thì in "Lỗi: <thông báo>" (kho giữ nguyên).
        - Nếu choice == "3" (Bán sách):
            + Hỏi mã sách và số lượng bán.
            + Gọi sell_book(books, code, qty_text) trong try...except ValueError:
                * Tìm sách theo mã (không có báo lỗi), kiểm tra số lượng nguyên dương,
                  kiểm tra qty <= số tồn (vượt tồn báo lỗi còn bao nhiêu cuốn).
                * Hợp lệ thì trừ tồn và in "Đã bán. <tên> còn <tồn mới> cuốn."
                * Bắt được ValueError thì in "Lỗi: <thông báo>".
        - Nếu choice == "4" (Top 3 sách tồn nhiều nhất):
            + Nếu books rỗng -> in "Kho sách đang trống."
            + Ngược lại -> gọi top_stock(books, 3) lấy danh sách tối đa 3 đầu sách tồn cao nhất
              mà không làm đổi thứ tự của books, rồi in ra kèm số thứ tự.
        - Nếu choice == "5" (Thoát):
            + In "Đã đóng sổ kho. Hẹn gặp lại!" và break thoát vòng lặp.
        - Ngược lại (lựa chọn không hợp lệ):
            + In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

- **Vì sao không được sắp xếp thẳng trên danh sách kho (`books.sort`):**
  Trong Python, `books` là một `list` khả biến được truyền theo tham chiếu. Nếu gọi `books.sort(...)` trực tiếp trên danh sách kho, thứ tự lưu trữ ban đầu của các đầu sách trong `books` sẽ bị thay đổi vĩnh viễn theo số lượng tồn. Khi đó, ở các lượt xem kho tiếp theo (chức năng 1), danh sách không còn giữ đúng thứ tự nhập kho gốc nữa, và nếu số tồn thay đổi về sau thì thứ tự ưu tiên ban đầu giữa các đầu sách bằng nhau cũng bị mất.

- **Cách làm và bộ nhớ phụ theo `n`:**
  Trong hàm `top_stock(books, k)`, ta dùng `sorted(books, key=lambda book: book[2], reverse=True)[:k]`. Hàm `sorted()` không sửa `books` gốc mà tạo ra một danh sách mới, đồng thời thuật toán Timsort của Python là sắp xếp ổn định (*stable sort*) nên các đầu sách có cùng số cuốn tồn (như `FB002` và `FB004` cùng tồn 25) vẫn giữ nguyên thứ tự xuất hiện ban đầu trong kho.
  Danh sách tạm do `sorted()` tạo ra chứa `n` tham chiếu trỏ tới các list con đầu sách sẵn có (không sao chép sâu từng cuốn sách), sau đó cắt lát `[:k]` lấy tối đa `3` phần tử. Vì vậy cách này tốn thêm bộ nhớ phụ là **`O(n)`** theo số đầu sách `n`.

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho sách | `O(n)` | Phải duyệt hết `n` đầu sách để in từng dòng và duyệt cộng dồn số cuốn cùng giá trị tồn (`số cuốn * giá bán`) trong `stock_summary`. |
| 2. Nhập sách | `O(n)` | Cần gọi `find_book` duyệt tuyến tính qua tối đa `n` đầu sách để kiểm tra mã đã tồn tại chưa; thao tác cộng tồn mất `O(1)` còn thêm sách mới (kiểm tra trùng mã rồi `append`) mất `O(n)`, nên tổng thể là `O(n)`. |
| 3. Bán sách | `O(n)` | Phải tìm đầu sách cần bán bằng `find_book` duyệt tuần tự tối đa `n` phần tử mất `O(n)`, các phép kiểm tra và trừ số tồn sau đó chỉ mất `O(1)`. |
| 4. Top 3 sách tồn nhiều nhất | `O(n log n)` | Hàm `sorted()` sắp xếp danh sách `n` đầu sách theo số lượng tồn bằng Timsort mất `O(n log n)`, bước cắt lấy 3 phần tử đầu và in ra chỉ mất `O(1)`. |
