from sqlalchemy import Column, Integer, String, Text
from app.db.database import Base

class Analysis(Base):
    __tablename__ = "analysis"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255))
    content = Column(Text)
    result = Column(String(50))
