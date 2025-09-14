from pydantic import BaseModel
from datetime import datetime

class SearchRequest(BaseModel):
    keyword: str
    platform: str  # 'instagram' ou 'tiktok'
    from_date: datetime = None

class LeadResponse(BaseModel):
    post_url: str
    user_name: str
    comment: str
    interest_level: float