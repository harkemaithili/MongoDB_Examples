import pymongo

# connect with mongoDb
client = pymongo.MongoClient("mongodb://localhost:27017")

# create a database 
db = client["project1"]

# create a collection inside the database
collection = db["stud_info"]

#use the for loop to get multiple data
for stud in records:
    print(stud)
    