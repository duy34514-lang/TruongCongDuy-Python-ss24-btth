class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price  # object[key] = -1

    def toggle_available(self):
        self.is_available = not self.is_available

    def show_info(self):
        status = "Đang bán" if self.is_available else "Ngừng bán"

        print(f'{self.code:<8}| 'f'{self.name:<20}| 'f'{self.price:<8}| 'f'{status}')


def check_code(menu, code):
    for drink in menu:
        if drink.code == code:
            return True
    return False


def add_drink(menu):
    code = input("Nhập mã món: ").strip()

    if check_code(menu, code):
        print("Mã món đã tồn tại trong hệ thống!")
        return

    name = input("Nhập tên món: ")

    try:
        price = float(input("Nhập giá bán: "))

        if price <= 0:
            print("Giá bán không hợp lệ!")
            return

    except ValueError:
        print("Giá bán không hợp lệ!")
        return

    new_drink = Drink(code, name, price)

    menu.append(new_drink)

    print(f"Đã thêm món {name} vào thực đơn!")


def update_status(menu):
    code = input("Nhập mã món cần cập nhật: ").strip().upper()

    for drink in menu:

        if drink.code == code:

            drink.toggle_available()

            status = (
                "Đang bán"
                if drink.is_available
                else "Ngừng bán"
            )

            print(f"Đã cập nhật trạng thái món {code}.")
            print(f"Trạng thái hiện tại: {status}")

            return

    print("Không tìm thấy món có mã này!")


def main():

    menu = [
        Drink("CF01", "Cà phê sữa", 35000),
        Drink("TS01", "Trà sữa matcha", 45000),
        Drink("TD01", "Trà đào cam sả", 40000)
    ]

    while True:

        print("""
=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===

1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình

==============================================
""")

        choice = input("Chọn chức năng (1-4): ")

        match choice:

            case "1":

                print("\n--- DANH SÁCH ĐỒ UỐNG ---")

                print(
                    "Mã món  | Tên món              | Giá bán | Trạng thái"
                )

                print("-"*60)

                for drink in menu:
                    drink.show_info()

            case "2":
                add_drink(menu)

            case "3":
                update_status(menu)

            case "4":
                print("Thoát chương trình")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


main()
