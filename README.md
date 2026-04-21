# Real Estate Assistant Chatbot

This project is a real estate assistant chatbot built with a React frontend and a FastAPI backend. It integrates MongoDB for memory management and Pinecone for vector search (RAG pipeline) using Gemini models.

## Tech Stack
- **Frontend**: React (Vite)
- **Backend**: FastAPI
- **Database**: MongoDB
- **Vector Database**: Pinecone
- **LLM / Embeddings**: Google Gemini (`gemini-3.0-flash` & `embedding-001`)

## Prerequisites
- Node.js (for running the frontend)
- Python 3.9+ (for running the backend)
- MongoDB installed and running locally on port `27017`
- A Google API Key (for Gemini)
- A Pinecone API Key

## Setup Instructions

### 1. Backend Setup

1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure Environment Variables:
   Open `backend/.env` and fill in your API keys:
   ```env
   PINECONE_API_KEY="your-pinecone-api-key"
   PINECONE_INDEX_NAME="property-data"
   GOOGLE_API_KEY="your-google-api-key"
   MONGODB_URL="mongodb://localhost:27017"
   ```
   **Important:** Create an index in Pinecone named `property-data` with dimensions set to `768` and metric as `cosine`.

4. Start the backend server:
   ```bash
   uvicorn main:app --reload
   ```
   The API will be running at `http://localhost:8000`

### 2. Frontend Setup

1. Navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the Vite development server:
   ```bash
   npm run dev
   ```

## Usage

1. **Admin / Data Management**:
   Go to the "Data Management" tab in the frontend. You can add new properties here. The backend will automatically generate an embedding using `embedding-001` and upload it to Pinecone alongside the metadata.
   
2. **Assistant Chat**:
   Go to the "Assistant Chat" tab. You can ask:
   - General queries: "Is it a good time to invest in real estate?"
   - Property search: "I'm looking for a residential property in Beverly Hills with a pool."

The backend will classify the query, maintain the last 5 interactions via MongoDB, retrieve properties from Pinecone when appropriate, and generate concise, friendly responses using Gemini.
