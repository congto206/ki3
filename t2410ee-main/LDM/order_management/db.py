from pymongo import MongoClient

def get_db():
    # Kết nối MongoDB (ở đây là local, nếu bạn dùng Mongo Atlas thì dán URI vào đây)
    client = MongoClient("mongodb://localhost:27017/")
    db = client["ecommerce_db"]  # Tên database
    return db
