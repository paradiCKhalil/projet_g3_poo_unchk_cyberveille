from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum

class NiveauAlerte(str, Enum):
    FAIBLE = "faible"
    MOYEN = "moyen"
    ELEVE = "élevé"
    CRITIQUE = "critique"

class StatutAlerte(str, Enum):
    EN_ATTENTE = "en_attente"
    VALIDEE = "validée"
    REJETEE = "rejetée"

class Alerte(BaseModel):
    id: Optional[int] = None
    titre: str
    description: str
    niveau: NiveauAlerte
    statut: StatutAlerte = StatutAlerte.EN_ATTENTE
    date_creation: datetime
    date_validation: Optional[datetime] = None
    analyste_id: Optional[int] = None
    source_id: int
    
    class Config:
        from_attributes = True

class AlerteCreate(BaseModel):
    titre: str
    description: str
    niveau: NiveauAlerte
    source_id: int