from sqlalchemy import Column, Integer, String, Float, DateTime
from .database import Base

class Lead(Base):
    __tablename__ = "leads"
    id = Column(Integer, primary_key=True, index=True)
    platform = Column(String)
    post_url = Column(String)
    keyword = Column(String)
    post_date = Column(DateTime)
    user_name = Column(String)
    comment = Column(String)
    interest_level = Column(Float)