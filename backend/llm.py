import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)

model_flash = genai.GenerativeModel('gemini-flash-latest')

def get_embedding(text: str):
    # Using gemini-embedding-001 model
    result = genai.embed_content(
        model="models/gemini-embedding-001",
        content=text,
        task_type="retrieval_document",
        output_dimensionality=768
    )
    return result['embedding']

def classify_query(query: str, history: str = "") -> str:
    prompt = f"""
    You are a real estate assistant. Classify the following user query into one of these two categories exactly:
    "General Query" OR "Property Search / Recommendation"
    
    Category definitions:
    1. General Query: Real estate advice, trends, investment insights, financing, legal basics. No need for database retrieval.
    2. Property Search / Recommendation: Queries involving buying, renting, or finding properties. Includes filters like budget, location, amenities, property type.
    
    Context (Recent interactions):
    {history}

    User Query: {query}
    
    Output ONLY the exact category name.
    """
    response = model_flash.generate_content(prompt)
    classification = response.text.strip()
    if "General" in classification:
        return "General Query"
    else:
        return "Property Search / Recommendation"

def handle_general_query(query: str, history: str = "") -> str:
    prompt = f"""
    You are a friendly real estate assistant. 
    Provide real estate advice, current market trends, or investment insights.
    
    Guidelines:
    - Keep responses friendly, concise, and under 100 words.
    - Stay strictly within the real estate domain.
    - If a query is out of scope, politely decline and explain your capabilities.
    - Prefer clear, actionable insights over generic responses.
    
    Context (Recent interactions):
    {history}
    
    User Query: {query}
    """
    response = model_flash.generate_content(prompt)
    return response.text

def generate_recommendation(query: str, retrieved_properties: list, history: str = "") -> str:
    context_str = ""
    for idx, prop in enumerate(retrieved_properties):
        context_str += f"\nProperty {idx+1}:\n"
        context_str += f"Name: {prop.get('property_name')}\n"
        context_str += f"Price: {prop.get('price')}\n"
        context_str += f"Location: {prop.get('location')}\n"
        context_str += f"Type: {prop.get('property_type')}\n"
        context_str += f"Amenities: {', '.join(prop.get('amenities', []))}\n"
        if prop.get('additional_information'):
            context_str += f"Additional Info: {prop.get('additional_information')}\n"

    prompt = f"""
    You are a friendly real estate assistant helping a user find a property.
    
    Guidelines:
    - Keep responses friendly, concise, and under 100 words.
    - Stay strictly within the real estate domain.
    - Highlight key attributes (price, location, amenities, type).
    - Provide clear reasoning for your recommendations based on the retrieved properties and the user's query.
    
    Context (Recent interactions):
    {history}
    
    Retrieved Properties:
    {context_str}
    
    User Query: {query}
    """
    response = model_flash.generate_content(prompt)
    return response.text
