import os

from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo.errors import ConnectionFailure



load_dotenv(".env")

async def get_session():
    
    try:
        client = AsyncIOMotorClient(os.getenv("MONGO_URI"))
        print("Sucesso ao se conectar ao MongoDB")

        return client
    except ConnectionFailure as e:
        print(f"Erro ao conectar ao MongoDB: {e}")

        return None