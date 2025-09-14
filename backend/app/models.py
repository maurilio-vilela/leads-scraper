from sqlalchemy import Column, Integer, String, Float, DateTime
from .database import Base

class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    platform = Column(String(20), nullable=False)
    post_url = Column(String(255), nullable=False)
    keyword = Column(String(100), nullable=False)
    post_date = Column(DateTime)
    user_name = Column(String(100), nullable=False)
    comment = Column(String)
    interest_level = Column(Float)
    created_at = Column(DateTime, server_default="CURRENT_TIMESTAMP")