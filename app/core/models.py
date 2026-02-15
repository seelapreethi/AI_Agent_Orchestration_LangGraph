from sqlalchemy import Column, String, Text, Boolean
from app.core.database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(String, primary_key=True, index=True)
    status = Column(String, nullable=False)
    result = Column(Text, nullable=True)
    approved = Column(Boolean, default=False)
