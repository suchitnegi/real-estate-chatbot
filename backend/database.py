import os
from pinecone import Pinecone
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

# Initialize MongoDB
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
mongo_client = AsyncIOMotorClient(MONGODB_URL)
db = mongo_client["real_estate_chatbot"]
memory_collection = db["memory"]

# Initialize Pinecone
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY", "")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME", "property-data")

if PINECONE_API_KEY:
    pc = Pinecone(api_key=PINECONE_API_KEY)
    pinecone_index = pc.Index(PINECONE_INDEX_NAME)
else:
    pinecone_index = None

async def save_interaction(user_id: str, query: str, response: str):
    await memory_collection.insert_one({
        "user_id": user_id,
        "query": query,
        "response": response
    })

async def get_recent_interactions(user_id: str, limit: int = 5):
    cursor = memory_collection.find({"user_id": user_id}).sort("_id", -1).limit(limit)
    interactions = await cursor.to_list(length=limit)
    # Reverse to get chronological order
    return interactions[::-1]
