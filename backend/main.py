from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uuid

from models import PropertySchema, QueryRequest, QueryResponse, UploadResponse
from database import pinecone_index, save_interaction, get_recent_interactions
from llm import get_embedding, classify_query, handle_general_query, generate_recommendation

app = FastAPI(title="Real Estate Assistant Chatbot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/admin/upload-property", response_model=UploadResponse)
async def upload_property(prop: PropertySchema):
    try:
        # Create a string representation for embedding
        text_to_embed = f"Property Name: {prop.property_name}\nPrice: {prop.price}\nLocation: {prop.location}\nAmenities: {', '.join(prop.amenities)}\nType: {prop.property_type}\nAdditional: {prop.additional_information}"
        
        # Get embedding (768 dimensions)
        embedding = get_embedding(text_to_embed)
        
        property_id = str(uuid.uuid4())
        
        # Metadata
        metadata = prop.model_dump() if hasattr(prop, "model_dump") else prop.dict()
        
        # Upload to Pinecone
        if pinecone_index is not None:
            pinecone_index.upsert(vectors=[{"id": property_id, "values": embedding, "metadata": metadata}])
        else:
            print("WARNING: Pinecone index is not initialized. Check PINECONE_API_KEY.")
            
        return UploadResponse(message="Property uploaded successfully", property_id=property_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/user/query", response_model=QueryResponse)
async def user_query(req: QueryRequest):
    try:
        # Retrieve history
        recent_interactions = await get_recent_interactions(req.user_id, limit=5)
        history_str = ""
        for inter in recent_interactions:
            history_str += f"User: {inter.get('query')}\nAssistant: {inter.get('response')}\n"
            
        # Classify query
        classification = classify_query(req.query, history_str)
        
        response_text = ""
        
        if "General" in classification:
            response_text = handle_general_query(req.query, history_str)
        else:
            # Property search
            query_embedding = get_embedding(req.query)
            
            retrieved_properties = []
            if pinecone_index is not None:
                # Query pinecone
                search_results = pinecone_index.query(
                    vector=query_embedding,
                    top_k=3,
                    include_metadata=True
                )
                
                for match in search_results.get("matches", []):
                    retrieved_properties.append(match.get("metadata", {}))
            
            response_text = generate_recommendation(req.query, retrieved_properties, history_str)
            
        # Save to memory
        await save_interaction(req.user_id, req.query, response_text)
        
        return QueryResponse(response=response_text)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
