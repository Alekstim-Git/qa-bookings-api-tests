from bson import ObjectId
from pymongo import MongoClient

MONGO_URL = "mongodb://localhost:27018"

client = MongoClient(MONGO_URL, serverSelectionTimeoutMS=5000)
print("ping:", client.admin.command("ping"))
print("databases:", client.list_database_names())

db = client["qa_bookings_v3"]
print("collections:", db.list_collection_names())

bookings = db["bookings"]
print("bookings in database:", bookings.count_documents({}))

document = bookings.find_one({"name": "Anna Levi"})
print(document)

booking_id = str(document["_id"])
print("id as text:", booking_id)
print("find by text:", bookings.find_one({"_id": booking_id}))

found = bookings.find_one({"_id": ObjectId(booking_id)})
print("find by ObjectId:", found["name"], found["roomNumber"])

client.close()