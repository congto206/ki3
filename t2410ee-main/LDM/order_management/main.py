from create_order import create_order
from update_order import update_order
from stats_order import get_statistics

def main():
    while True:
        print("""
==============================
 QUẢN LÝ ĐƠN HÀNG (MongoDB)
==============================
1. Tạo đơn hàng mới
2. Cập nhật trạng thái đơn hàng
3. Xem thống kê
4. Thoát
""")
        choice = input("👉 Nhập lựa chọn (1-4): ")

        if choice == "1":
            order_id = int(input("Nhập ID đơn hàng: "))
            name = input("Nhập tên khách hàng: ")
            amount = float(input("Nhập tổng tiền: "))
            create_order(order_id, name, amount)

        elif choice == "2":
            order_id = int(input("Nhập ID đơn hàng cần cập nhật: "))
            status = input("Nhập trạng thái mới (pending/completed): ")
            update_order(order_id, status)

        elif choice == "3":
            get_statistics()

        elif choice == "4":
            print("👋 Thoát chương trình.")
            break

        else:
            print("❌ Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()
