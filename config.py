import os

BASE_URL =os.getenv("BASE_URL", "http://localhost:8080")

ADMIN = {"email": "admin@qabookings.test", "password": "Admin123!"}
USER = {"email": "anna@qabookings.test", "password": "Anna123!"}
MONGO_URL = os.getenv("MONGO_URL","mongodb://localhost:27018")