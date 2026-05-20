from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class ConsultRequest(BaseModel):
    user_input: str
    city: str
    address: Optional[str] = None
    desired_month: Optional[str] = None
    budget: str = "500-800"
    self_build: bool = False

class ConsultResponse(BaseModel):
    answer: str
    foundation_type: str
    cost_estimate: Dict[str, Any]
    weather_recommendation: Dict[str, Any]
    stores: List[Dict]
    sources: List[str]
    city: str