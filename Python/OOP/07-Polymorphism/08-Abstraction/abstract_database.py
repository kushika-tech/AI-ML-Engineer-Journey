from abc import ABC, abstractmethod


class Database(ABC):
    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def fetch_data(self):
        pass


class MySQL(Database):
    def connect(self):
        print("Connected to MySQL database")

    def fetch_data(self):
        print("Fetching data from MySQL")


class MongoDB(Database):
    def connect(self):
        print("Connected to MongoDB database")

    def fetch_data(self):
        print("Fetching data from MongoDB")


choice = input("Choose database (mysql/mongodb): ").lower()

if choice == "mysql":
    db = MySQL()
elif choice == "mongodb":
    db = MongoDB()
else:
    print("Invalid database")
    exit()

db.connect()
db.fetch_data()
