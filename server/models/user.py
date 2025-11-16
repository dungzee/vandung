# models/user.py
from sqlalchemy import Column, Integer, String
from config.db import Base

class User(Base):
    __tablename__ = "user" 
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
