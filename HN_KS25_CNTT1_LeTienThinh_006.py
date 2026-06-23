from tabulate import tabulate

class MovieTicket:
    def __init__(self, id, customer_name, movie_name, ticket_price, quantity, discount):
        self.id = id
        self.customer_name = customer_name
        self.movie_name = movie_name
        self.ticket_price = ticket_price
        self.quantity = quantity
        self.discount = discount

        self.total_revenue = 0
        self.revenue_type = ""

        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        self.total_revenue = self.ticket_price * self.quantity - self.discount

        if self.total_revenue < 0:
            self.total_revenue = 0

    def classify_revenue(self):
        if self.total_revenue < 200000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 500000:
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 1000000:
            self.revenue_type = "Cao"
        else:
            self.revenue_type = "Rất cao"


def input_not_none(field_name):
    while True:
        value = input(f"Nhập {field_name}: ").strip()

        if value != "":
            return value

        print(f"{field_name} không được để trống!")


class MovieTicketManager:
    def __init__(self):
        self.tickets = []

    def add_ticket(self):
        while True:
            ticket_id = input_not_none("mã vé").upper()

            duplicate = False

            for ticket in self.tickets:
                if ticket.id == ticket_id:
                    duplicate = True
                    break

            if duplicate:
                print("Mã vé không được trùng!")
            else:
                break

        customer_name = input_not_none("tên khách hàng").title()
        movie_name = input_not_none("tên phim").title()

        while True:
            try:
                ticket_price = int(input_not_none("giá một vé"))

                if ticket_price < 0:
                    print("Giá một vé phải lớn hơn hoặc bằng 0!")
                    continue

                break

            except ValueError:
                print("Giá một vé phải là số!")

        while True:
            try:
                quantity = int(input_not_none("số lượng vé"))

                if quantity < 1 or quantity > 100:
                    print("Số lượng vé phải là số nguyên từ 1 đến 100!")
                    continue
                break

            except ValueError:
                print("Số lượng vé phải là số nguyên từ 1 đến 100!")

        while True:
            try:
                discount = int(input_not_none("giảm giá"))

                if discount < 0:
                    print("Giảm giá phải lớn hơn hoặc bằng 0!")
                    continue
                break

            except ValueError:
                print("Giảm giá phải là số!")

        ticket = MovieTicket(
            ticket_id,
            customer_name,
            movie_name,
            ticket_price,
            quantity,
            discount
        )

        self.tickets.append(ticket)

        print("Thêm vé xem phim thành công!")

    def show_all(self):
        if not self.tickets:
            print("Danh sách vé xem phim đang rỗng!")
            return
        data = []

        for ticket in self.tickets:
            data.append([
                ticket.id,
                ticket.customer_name,
                ticket.movie_name,
                ticket.ticket_price,
                ticket.quantity,
                ticket.discount,
                ticket.total_revenue,
                ticket.revenue_type
            ])

        print(tabulate(
            data,
            headers=[
                "Mã vé",
                "Tên khách hàng",
                "Tên phim",
                "Giá một vé",
                "Số lượng vé",
                "Giảm giá",
                "Tổng doanh thu",
                "Phân loại doanh thu"
            ],
            tablefmt="grid"
        ))

    def update_ticket(self):
        update_id = input_not_none("mã vé cần cập nhật").upper()

        for ticket in self.tickets:
            if ticket.id == update_id:

                while True:
                    try:
                        ticket_price = int(input_not_none("giá một vé"))

                        if ticket_price < 0:
                            print("Giá một vé phải lớn hơn hoặc bằng 0!")
                            continue

                        break

                    except ValueError:
                        print("Giá một vé phải là số!")

                while True:
                    try:
                        quantity = int(input_not_none("số lượng vé"))

                        if quantity < 1 or quantity > 100:
                            print("Số lượng vé phải là số nguyên từ 1 đến 100!")
                            continue

                        break

                    except ValueError:
                        print("Số lượng vé phải là số nguyên!")

                while True:
                    try:
                        discount = int(input_not_none("giảm giá"))

                        if discount < 0:
                            print("Giảm giá phải lớn hơn hoặc bằng 0!")
                            continue

                        break

                    except ValueError:
                        print("Giảm giá phải là số!")

                ticket.ticket_price = ticket_price
                ticket.quantity = quantity
                ticket.discount = discount

                ticket.calculate_revenue()
                ticket.classify_revenue()

                print("Cập nhật vé xem phim thành công!")
                return

        print("Không tìm thấy vé xem phim cần cập nhật!")

    def delete_ticket(self):
        delete_id = input_not_none("mã vé cần xóa").upper()

        for ticket in self.tickets:
            if ticket.id == delete_id:

                choice = input(
                    "Bạn có chắc muốn xóa vé xem phim này không? (Y/N): "
                ).strip()

                if choice.lower() == "y":
                    self.tickets.remove(ticket)
                    print("Xóa vé xem phim thành công!")

                elif choice.lower() == "n":
                    print("Đã hủy thao tác xóa!")

                else:
                    print("Lựa chọn không hợp lệ!")

                return

        print("Không tìm thấy vé xem phim cần xóa!")

    def search_ticket(self):
        keyword = input_not_none("từ khóa tìm kiếm").title()
        result = []

        for ticket in self.tickets:
            if keyword in ticket.customer_name.lower() or keyword in ticket.movie_name.lower():
                result.append([
                    ticket.id,
                    ticket.customer_name,
                    ticket.movie_name,
                    ticket.ticket_price,
                    ticket.quantity,
                    ticket.discount,
                    ticket.total_revenue,
                    ticket.revenue_type
                ])

        if not result:
            print("Không tìm thấy vé xem phim phù hợp!")
            return

        print(tabulate(
            result,
            headers=[
                "Mã vé",
                "Tên khách hàng",
                "Tên phim",
                "Giá một vé",
                "Số lượng vé",
                "Giảm giá",
                "Tổng doanh thu",
                "Phân loại doanh thu"
            ],
            tablefmt="grid"
        ))


manager = MovieTicketManager()

while True:
    choose = input("""
================ MENU ================
1. Hiển thị danh sách vé xem phim
2. Thêm vé xem phim mới
3. Cập nhật vé xem phim
4. Xóa vé xem phim
5. Tìm kiếm vé xem phim
6. Thoát
=====================================
Nhập lựa chọn của bạn: """)

    match choose:
        case "1":
            manager.show_all()

        case "2":
            manager.add_ticket()

        case "3":
            manager.update_ticket()

        case "4":
            manager.delete_ticket()

        case "5":
            manager.search_ticket()

        case "6":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé xem phim!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")
