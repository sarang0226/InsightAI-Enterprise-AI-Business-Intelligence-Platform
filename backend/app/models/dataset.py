from sqlalchemy import Column, Integer, String
from backend.app.core.database import Base

class Dataset(Base):
    __tablename__ = 'datasets'
    id = Column(Integer, primary_key=True, index=True)
