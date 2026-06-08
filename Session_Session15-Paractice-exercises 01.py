inventory_stock = 100
total_revenue = 0.0


def add_stock(amount):
    """
    Add new stock to the warehouse.

    Parameters:
        amount (int): Number of products to add. Must be greater than 0.

    Returns:
        None. Directly updates the global variable inventory_stock.
    """
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def calculate_final_price(quantity, price):
    """
    Calculate the final total of an order, including discount and VAT.

    Parameters:
        quantity (int): Number of products purchased.
        price (float): Unit price of one product (USD).

    Returns:
        float: Final total after applying 10% discount (if subtotal >= 1000) and 8% VAT.
    """
    subtotal = quantity * price
    discount = 0.0
    if subtotal >= 1000:
        discount = subtotal * 0.10
    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price}")
    print(f"Tạm tính: ${subtotal}")
    if discount > 0:
        print(f"Giảm giá (10%): ${discount}")
    print(f"Thuế VAT (8%): ${round(vat, 2)}")
    print(f"Tổng thanh toán: ${round(final_total, 2)}")

    return final_total


def process_sale(quantity):
    global inventory_stock, total_revenue

    if inventory_stock < quantity:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return

    try:
        price_input = input("Nhập đơn giá ($): ").strip()
        price = float(price_input)
    except ValueError:
        print("Dữ liệu nhập vào phải là số.")
        return

    if price <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    final_total = calculate_final_price(quantity, price)
    inventory_stock -= quantity
    total_revenue += final_total
    print("Đã bán thành công!")


def print_report():
    """
    Print a business overview report to the screen.

    Reads the two global variables inventory_stock and total_revenue,
    then displays the current stock level and cumulative total revenue.

    Parameters: None.
    Returns: None.
    """
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")


def main():
    while True:
        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")
        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                print("--- NHẬP HÀNG ---")
                raw = input("Nhập số lượng sản phẩm muốn thêm: ").strip()
                if not raw.isdigit():
                    print("Dữ liệu nhập vào phải là số nguyên.")
                    continue
                amount = int(raw)
                if amount <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue
                add_stock(amount)

            case "2":
                print("--- BÁN HÀNG ---")
                raw = input("Nhập số lượng mua: ").strip()
                if not raw.isdigit():
                    print("Dữ liệu nhập vào phải là số nguyên.")
                    continue
                quantity = int(raw)
                if quantity <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue
                process_sale(quantity)

            case "3":
                print("--- BÁO CÁO KINH DOANH ---")
                print_report()

            case "4":
                print("Đã lưu dữ liệu. Tạm biệt!")
                break

            case _:
                print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 4.")


main()