from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class Rapport(BaseModel):
    id: Optional[int] = None
    titre: str
    periode_debut: datetime
    periode_fin: datetime
    date_generation: datetime
    analyste_id: int
    contenu: str
    valide: bool = False
    
    class Config:
        from_attributes = True

class RapportCreate(BaseModel):
    titre: str
    periode_debut: datetime
    periode_fin: datetime
    analyste_id: int