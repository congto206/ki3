from db import get_db

def update_order(order_id, new_status):
    db = get_db()
    orders = db.orders
    result = orders.update_one({"order_id": order_id}, {"$set": {"status": new_status}})
    if result.modified_count > 0:
        print(f"✅ Đã cập nhật đơn hàng {order_id} sang trạng thái '{new_status}'")
    else:
        print(f"⚠️ Không tìm thấy đơn hàng {order_id}")

# Ví dụ chạy thử
if __name__ == "__main__":
    update_order(1, "completed")
