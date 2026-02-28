from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from enum import Enum

class TypeRapport(str, Enum):
    SECURITE = "securite"
    PERFORMANCE = "performance"
    CONFORMITE = "conformite"
    AUDIT = "audit"
    INCIDENT = "incident"

class StatutDemande(str, Enum):
    EN_ATTENTE = "en_attente"
    EN_COURS = "en_cours"
    TERMINEE = "terminee"
    ANNULEE = "annulee"

class DemandeRapport(BaseModel):
    id: Optional[int] = None
    titre: str
    type_rapport: TypeRapport
    periode_debut: datetime
    periode_fin: datetime
    date_demande: datetime
    demandeur_id: int
    statut: StatutDemande = StatutDemande.EN_ATTENTE
    priorite: str = "moyenne"
    description: Optional[str] = None
    rapport_id: Optional[int] = None
    
    class Config:
        from_attributes = True

class DemandeRapportCreate(BaseModel):
    titre: str
    type_rapport: TypeRapport
    periode_debut: datetime
    periode_fin: datetime
    description: Optional[str] = None
    priorite: str = "moyenne"