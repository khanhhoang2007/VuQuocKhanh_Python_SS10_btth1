# 1. Phân tích và thiết kế giải pháp
# Phân tích Input / Output
# Input

# Người dùng nhập từ bàn phím:

# Dữ liệu	Kiểu dữ liệu
# Lựa chọn menu	int
# Mã sản phẩm	string
# Tên sản phẩm	string
# Số lượng	int
# Đơn giá	int

# Dữ liệu giỏ hàng:

# cart_items = [
#     ["P001", "Dien thoai iPhone 15", 1, 25000000],
#     ["P002", "Op lung Silicon", 2, 150000]
# ]

# Mỗi phần tử gồm:

# [ma_san_pham, ten_san_pham, so_luong, don_gia]
# Output

# Hệ thống hiển thị:

# Danh sách sản phẩm trong giỏ hàng
# Tổng số lượng sản phẩm
# Tổng tiền
# Thông báo thêm/sửa/xóa thành công
# Thông báo lỗi khi dữ liệu không hợp lệ
# Đề xuất giải pháp
# Các thao tác cần sử dụng
# Duyệt danh sách

# Dùng vòng lặp for để tìm sản phẩm theo mã.

# Thêm sản phẩm
# Nếu mã đã tồn tại:
# Cộng thêm số lượng
# Nếu chưa tồn tại:
# append() thêm sản phẩm mới
# Cập nhật số lượng
# Tìm theo mã sản phẩm
# Gán lại số lượng mới
# Xóa sản phẩm
# Dùng remove() hoặc pop()
# Tính tổng tiền

# Công thức:

# tong_tien += so_luong * don_gia
# Kiểm tra dữ liệu hợp lệ
# Kiểm tra menu
# Chỉ chấp nhận số từ 1 → 5
# Nếu nhập chữ hoặc ngoài phạm vi:
# Báo lỗi
# Kiểm tra số lượng và đơn giá
# Số lượng phải > 0
# Đơn giá phải >= 0
# Kiểm tra mã sản phẩm tồn tại
# Nếu không tìm thấy:
# Thông báo lỗi
# Thuật toán (Pseudocode)
# Khởi tạo cart_items

# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn

#     Nếu lựa chọn == 1:
#         Hiển thị giỏ hàng
#         Tính tổng số lượng
#         Tính tổng tiền

#     Nếu lựa chọn == 2:
#         Nhập mã, tên, số lượng, đơn giá
#         Kiểm tra dữ liệu hợp lệ

#         Nếu mã đã tồn tại:
#             cộng thêm số lượng
#         Ngược lại:
#             thêm sản phẩm mới

#     Nếu lựa chọn == 3:
#         Nhập mã sản phẩm
#         Nhập số lượng mới

#         Nếu tìm thấy:
#             cập nhật số lượng
#         Ngược lại:
#             báo không tồn tại

#     Nếu lựa chọn == 4:
#         Nhập mã sản phẩm

#         Nếu tìm thấy:
#             xóa sản phẩm
#         Ngược lại:
#             báo không tồn tại

#     Nếu lựa chọn == 5:
#         Kết thúc chương trình

#     Ngược lại:
#         Báo lỗi menu

# =========================
# SHOPEE CART MANAGEMENT
# =========================

# Danh sách giỏ hàng ban đầu
cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

# =========================
# Chương trình chính
# =========================
while True:

    print("\n========== MENU ==========")
    print("1. Xem gio hang")
    print("2. Them san pham")
    print("3. Cap nhat so luong")
    print("4. Xoa san pham")
    print("5. Thoat")

    choice = input("Nhap lua chon: ")

    # Kiểm tra menu hợp lệ
    if not choice.isdigit():
        print("Lua chon khong hop le.")
        continue

    choice = int(choice)

    # =========================
    # Chức năng 1: Xem giỏ hàng
    # =========================
    if choice == 1:

        total_quantity = 0
        total_money = 0

        print("\n===== GIO HANG =====")

        print(f"{'Ma SP':<10}{'Ten san pham':<30}{'So luong':<15}{'Don gia':<15}")

        for item in cart_items:

            product_id = item[0]
            product_name = item[1]
            quantity = item[2]
            price = item[3]

            print(f"{product_id:<10}{product_name:<30}{quantity:<15}{price:<15}")

            total_quantity += quantity
            total_money += quantity * price

        print("-" * 70)
        print("Tong so luong:", total_quantity)
        print("Tong tien:", total_money)

    # =========================
    # Chức năng 2: Thêm sản phẩm
    # =========================
    elif choice == 2:

        product_id = input("Nhap ma san pham: ")
        product_name = input("Nhap ten san pham: ")

        try:
            quantity = int(input("Nhap so luong: "))
            price = int(input("Nhap don gia: "))

            # Kiểm tra dữ liệu âm
            if quantity <= 0 or price < 0:
                print("So luong hoac don gia khong hop le.")
                continue

        except:
            print("Du lieu nhap vao khong hop le.")
            continue

        found = False

        # Kiểm tra mã đã tồn tại chưa
        for item in cart_items:

            if item[0] == product_id:

                item[2] += quantity
                found = True

                print("Da cong don so luong san pham.")
                break

        # Nếu chưa tồn tại thì thêm mới
        if found == False:

            new_product = [product_id, product_name, quantity, price]

            cart_items.append(new_product)

            print("Them san pham thanh cong.")

    # =========================
    # Chức năng 3: Cập nhật số lượng
    # =========================
    elif choice == 3:

        product_id = input("Nhap ma san pham can cap nhat: ")

        try:
            new_quantity = int(input("Nhap so luong moi: "))

            # Kiểm tra số lượng hợp lệ
            if new_quantity <= 0:
                print("So luong khong hop le.")
                continue

        except:
            print("Du lieu nhap vao khong hop le.")
            continue

        found = False

        # Tìm sản phẩm
        for item in cart_items:

            if item[0] == product_id:

                item[2] = new_quantity

                found = True

                print("Cap nhat so luong thanh cong.")

                break

        if found == False:
            print("Ma san pham khong ton tai trong gio hang.")

    # =========================
    # Chức năng 4: Xóa sản phẩm
    # =========================
    elif choice == 4:

        product_id = input("Nhap ma san pham can xoa: ")

        found = False

        # Tìm sản phẩm để xóa
        for item in cart_items:

            if item[0] == product_id:

                cart_items.remove(item)

                found = True

                print("Xoa san pham thanh cong.")

                break

        if found == False:
            print("Ma san pham khong ton tai trong gio hang.")

    # =========================
    # Chức năng 5: Thoát
    # =========================
    elif choice == 5:

        print("Thoat chuong trinh.")

        break

    # =========================
    # Menu không hợp lệ
    # =========================
    else:

        print("Vui long nhap tu 1 den 5.")