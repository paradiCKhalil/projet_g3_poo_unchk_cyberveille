from pydantic import BaseModel
from typing import Optional
from enum import Enum

class RoleUtilisateur(str, Enum):
    ADMINISTRATEUR = "administrateur"
    ANALYSTE = "analyste"
    EMPLOYE = "employe"

class Utilisateur(BaseModel):
    id: Optional[int] = None
    nom: str
    email: str
    role: RoleUtilisateur
    actif: bool = True
    
    class Config:
        from_attributes = True

class UtilisateurCreate(BaseModel):
    nom: str
    email: str
    role: RoleUtilisateur
    mot_de_passe: str

class UtilisateurLogin(BaseModel):
    email: str
    mot_de_passe: str