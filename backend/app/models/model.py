from sqlalchemy import Column, Integer, String
from backend.app.core.database import Base

class Model(Base):
    __tablename__ = 'models'
    id = Column(Integer, primary_key=True, index=True)
