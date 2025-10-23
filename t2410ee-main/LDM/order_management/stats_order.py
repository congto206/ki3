from db import get_db

def get_statistics():
    db = get_db()
    orders = db.orders
    total_orders = orders.count_documents({})
    total_completed = orders.count_documents({"status": "completed"})
    total_pending = orders.count_documents({"status": "pending"})
    total_amount = sum(order["total_amount"] for order in orders.find())

    print("📊 Thống kê đơn hàng:")
    print(f"  - Tổng số đơn: {total_orders}")
    print(f"  - Đơn đã hoàn tất: {total_completed}")
    print(f"  - Đơn đang xử lý: {total_pending}")
    print(f"  - Tổng doanh thu: {total_amount} VNĐ")

# Ví dụ chạy thử
if __name__ == "__main__":
    get_statistics()
