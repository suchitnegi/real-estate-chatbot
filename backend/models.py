from pydantic import BaseModel, Field
from typing import List, Optional

class PropertySchema(BaseModel):
    property_name: str
    price: float
    location: str
    amenities: List[str]
    property_type: str = Field(description="Commercial or Residential")
    additional_information: Optional[str] = None

class QueryRequest(BaseModel):
    query: str
    user_id: str = "default_user"

class QueryResponse(BaseModel):
    response: str

class UploadResponse(BaseModel):
    message: str
    property_id: str
