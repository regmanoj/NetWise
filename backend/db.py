import os
from pymongo import MongoClient

# Read Mongo URI from environment, default to local MongoDB
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017')

client = MongoClient(MONGO_URI)

# Database name
db = client['netwise']
