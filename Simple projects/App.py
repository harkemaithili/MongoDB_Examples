
# Import the library
import pymongo

# Connect with MongoDB
client = pymongo.MongoClient("mongodb://localhost:27017/")

# Create a database
db = client["project1"]

# Create a collection
collection = db["stud_info"]

# Insert one record
student = {
    "name": "Rahul",
    "age": 22,
    "course": "MCA"
}

collection.insert_one(student)

print("MongoDB connected successfully")
