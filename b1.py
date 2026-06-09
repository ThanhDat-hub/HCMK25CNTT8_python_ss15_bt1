inventory_stock = 100
total_revenue = 0.0


menu = """
========== TECHSTORE MANAGEMENT SYSTEM ==========

1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
"""


def add_stock(amount):
    global inventory_stock

    if amount <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def calculate_final_price(quantity, price):
    subtotal = quantity * price

    discount = 0
    if subtotal >= 1000:
        discount = subtotal * 0.1
        subtotal = subtotal - discount

    vat = subtotal * 0.08
    final_total = subtotal + vat

    print("\n--- HÓA ĐƠN ---")
    print(f"Số lượng: {quantity} | Đơn giá: {price}")
    print(f"Tạm tính: {quantity * price}")
    print(f"Giảm giá: {discount}")
    print(f"Thuế VAT: {vat}")
    print(f"Tổng thanh toán: {final_total}")

    return final_total


def process_sale(quantity, price):
    global inventory_stock, total_revenue

    if quantity <= 0 or price <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return

    final_total = calculate_final_price(quantity, price)

    inventory_stock -= quantity
    total_revenue += final_total

    print("\nĐã bán thành công!")


def print_report():
    print("\n========== BÁO CÁO KINH DOANH ==========")
    print(f"Tồn kho hiện tại: {inventory_stock}")
    print(f"Tổng doanh thu: {total_revenue}")
    print("========================================")

while True:
    print(menu)

    try:
        select = int(input("Chọn chức năng (1-4): "))
    except ValueError:
        print("Yêu cầu nhập số từ 1 đến 4!")
        continue

    if select == 1:
        print("\n--- NHẬP HÀNG ---")
        try:
            amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
        except ValueError:
            print("Số lượng phải là số!")
        else:
            add_stock(amount)

    elif select == 2:
        print("\n--- BÁN HÀNG ---")
        try:
            quantity = int(input("Nhập số lượng mua: "))
            price = float(input("Nhập đơn giá: "))
        except ValueError:
            print("Dữ liệu phải là số!")
        else:
            process_sale(quantity, price)

    elif select == 3:
        print_report()

    elif select == 4:
        print("Thoát chương trình thành công!")
        break

    else:
        print("Vui lòng chọn đúng chức năng từ 1 - 4!")