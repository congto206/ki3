from pymongo import MongoClient

connect_string = "mongodb://127.0.0.1:27017/"

client = MongoClient(connect_string)
db = client["demo"]
collection = db["products"]

if collection is not None:
    print("Connection to MongoDB successful!")
    documents = collection.find()
    for doc in documents:
        print(doc.get("product_name"))
        print(doc.get("price"))
        print(doc.get("qty"))
        print(doc.get("unit"))
        print("______")
else:
    print("connection to mongodb failed.")
    