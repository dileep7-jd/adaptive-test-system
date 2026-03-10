from pymongo import MongoClient

# paste your MongoDB connection string here
client = MongoClient("mongodb+srv://smgarmy60_db_user:E8Sh1fLe5bZR7QXM@project1.92episw.mongodb.net/?appName=project1")

db = client["adaptive_test"]

questions_collection = db["questions"]
sessions_collection = db["sessions"]

print("Database connected successfully")