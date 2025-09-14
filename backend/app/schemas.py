from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class SearchRequest(BaseModel):
    keyword: str
    platform: str  # 'instagram' ou 'tiktok'
    from_date: Optional[datetime] = None

class LeadResponse(BaseModel):
    id: int
    platform: str
    post_url: str
    keyword: str
    post_date: Optional[datetime]
    user_name: str
    comment: Optional[str]
    interest_level: float
    created_at: datetime

    class Config:
        from_attributes = True