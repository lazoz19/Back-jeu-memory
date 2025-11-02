from sqlalchemy import Column, Integer, String
from database import Base

class User(Base):
    __tablename__ = "games"

    id = Column(Integer, primary_key=True, index=True)
    duration_seconds = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

