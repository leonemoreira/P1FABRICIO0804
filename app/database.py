from pymongo import MongoClient
import os

# Dentro do Docker, vamos usar o nome do serviço 'mongodb' como host.
MONGO_URL = os.getenv("MONGO_URL", "mongodb://mongodb:27017")

client = MongoClient(MONGO_URL)

db = client["biblioteca_db"]

livros_collection = db["livros"]
