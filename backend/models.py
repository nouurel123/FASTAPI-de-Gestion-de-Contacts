from sqlalchemy import Column, Integer, String
from database import Base
from pydantic import BaseModel

class Person(Base):
    __tablename__ = "persons"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, nullable=False)
    prenom = Column(String, nullable=False)
    telephone = Column(String, unique=True, nullable=False)

class PersonCreate(BaseModel):
    nom: str
    prenom: str
    telephone: str

class PersonResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    telephone: str

    class Config:
        from_attributes = True
