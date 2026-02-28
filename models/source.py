from pydantic import BaseModel
from typing import Optional

class Source(BaseModel):
    id: Optional[int] = None
    nom: str
    url: str
    type_source: str
    actif: bool = True
    
    class Config:
        from_attributes = True

class SourceCreate(BaseModel):
    nom: str
    url: str
    type_source: str