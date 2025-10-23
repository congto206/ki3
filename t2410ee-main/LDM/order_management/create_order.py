from db import get_db

def create_order(order_id, customer_name, total_amount, status="pending"):
    db = get_db()
    orders = db.orders
    order = {
        "order_id": order_id,
        "customer_name": customer_name,
        "total_amount": total_amount,
        "status": status
    }
    result = orders.insert_one(order)
    print(f"✅ Đã tạo đơn hàng {order_id}, _id: {result.inserted_id}")

# Ví dụ chạy thử
if __name__ == "__main__":
    create_order(1, "Nguyễn Văn A", 250000)
    create_order(2, "Trần Thị B", 120000)
