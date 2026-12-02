"""Chương trình menu dòng lệnh cho kho sách Fahasa. Chạy: python main.py"""
from kho_sach import make_books, money, format_book, stock_summary, find_book, add_stock, add_book, sell_book, top_stock


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def show_books(books):
    """Chức năng 1: mỗi đầu sách một dòng có số thứ tự, rồi dòng tổng; kho rỗng in "Kho sách đang trống."."""
    if len(books) == 0:
        print("Kho sách đang trống.")
        return

    for i in range(len(books)):
        print(f"{i + 1}. {format_book(books[i])}")

    so_dau_sach, tong_cuon, tri_gia = stock_summary(books)
    print(f"Tổng: {so_dau_sach} đầu sách, {tong_cuon} cuốn, trị giá {money(tri_gia)}")


def receive_menu(books):
    """Chức năng 2: hỏi mã; mã đã có thì chỉ hỏi số lượng nhập thêm, mã mới thì hỏi tên, giá, số lượng."""
    ma_nhap = input("Mã sách: ")
    sach = find_book(books, ma_nhap)

    # Nếu mã đã có sẵn trong kho thì chỉ cộng thêm tồn
    if sach is not None:
        print(f"Mã đã có: {sach[1]} (tồn {sach[2]}).")
        sl_them = input("Số lượng nhập thêm: ")
        try:
            ton_moi = add_stock(sach, sl_them)
            print(f"Đã cộng thêm sách. Tồn mới: {ton_moi}.")
        except ValueError as e:
            print(f"Lỗi: {e}")
    else:
        ten_sach = input("Tên sách: ")
        gia_ban = input("Giá bán (đồng): ")
        sl_nhap = input("Số lượng nhập: ")
        try:
            sach_moi = add_book(books, ma_nhap, ten_sach, gia_ban, sl_nhap)
            print(f"Đã thêm sách mới {sach_moi[0]}. Kho có {len(books)} đầu sách.")
        except ValueError as e:
            print(f"Lỗi: {e}")


def sell_menu(books):
    """Chức năng 3: hỏi mã và số lượng bán; in kết quả hoặc "Lỗi: <thông báo>"."""
    ma_nhap = input("Mã sách: ")
    sl_ban = input("Số lượng bán: ")

    try:
        sach_da_ban = sell_book(books, ma_nhap, sl_ban)
        print(f"Đã bán. {sach_da_ban[1]} còn {sach_da_ban[2]} cuốn.")
    except ValueError as e:
        print(f"Lỗi: {e}")


def top_menu(books):
    """Chức năng 4: in "Top 3 sách tồn nhiều nhất:" và các dòng có số thứ tự; kho rỗng in "Kho sách đang trống."."""
    if len(books) == 0:
        print("Kho sách đang trống.")
        return

    print("Top 3 sách tồn nhiều nhất:")
    ds_top = top_stock(books, 3)
    for idx, b in enumerate(ds_top, 1):
        print(f"{idx}. {format_book(b)}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5, gọi chức năng tương ứng; lựa chọn sai in thông báo và hỏi lại."""
    books = make_books()

    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()

        if lua_chon == "1":
            show_books(books)
        elif lua_chon == "2":
            receive_menu(books)
        elif lua_chon == "3":
            sell_menu(books)
        elif lua_chon == "4":
            top_menu(books)
        elif lua_chon == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
