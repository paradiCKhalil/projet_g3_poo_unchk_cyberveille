
from fastapi import FastAPI, Request, Form, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from starlette.middleware.sessions import SessionMiddleware
from typing import List, Optional
from datetime import datetime, timedelta
import uuid

from models.utilisateur import Utilisateur, UtilisateurCreate, UtilisateurLogin, RoleUtilisateur
from models.alerte import Alerte, AlerteCreate, NiveauAlerte, StatutAlerte
from models.rapport import Rapport, RapportCreate
from models.source import Source, SourceCreate


app = FastAPI(title="groupe3Project_poo_unchk_G3_S1_M1_sriv")
# Ajout du SessionMiddleware pour la gestion de session
app.add_middleware(
    SessionMiddleware,
    secret_key="sessions_g3_poo_s1m1sriv_unchk"  # Remplacez par une clé forte en production
)

# Configuration des templates et fichiers statiques
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Base de données simulée
utilisateurs_db = []
alertes_db = []
rapports_db = []
sources_db = []

# Utilisateur actuellement connecté
utilisateur_actuel = None

# Données de démonstration
def initialiser_donnees_test():
    global utilisateurs_db, alertes_db, rapports_db, sources_db
    
    # Sources
    sources_db = [
        Source(id=1, nom="ANSSI", url="https://www.ssi.gouv.fr", type_source="officielle"),
        Source(id=2, nom="CERT-FR", url="https://www.cert.ssi.gouv.fr", type_source="officielle"),
        Source(id=3, nom="Cybermalveillance.gouv.fr", url="https://www.cybermalveillance.gouv.fr", type_source="aide"),
        

    ]
    
    # Utilisateurs
    utilisateurs_db = [
        Utilisateur(id=1, nom="Admin System", email="admin@pme.com", role=RoleUtilisateur.ADMINISTRATEUR),
        Utilisateur(id=2, nom="Analyste Securite", email="analyste@pme.com", role=RoleUtilisateur.ANALYSTE),
        Utilisateur(id=3, nom="Employe PME", email="employe@pme.com", role=RoleUtilisateur.EMPLOYE)
    ]
    
    # Alertes
    alertes_db = [
        Alerte(
            id=1, 
            titre="Phishing ciblé sur les PME", 
            description="Nouvelle campagne de phishing visant spécifiquement les petites et moyennes entreprises",
            niveau=NiveauAlerte.ELEVE,
            statut=StatutAlerte.VALIDEE,
            date_creation=datetime.now() - timedelta(days=2),
            date_validation=datetime.now() - timedelta(days=1),
            analyste_id=2,
            source_id=1
        ),
        Alerte(
            id=2, 
            titre="Vulnérabilité WordPress critique", 
            description="Une vulnérabilité critique affecte les versions récentes de WordPress",
            niveau=NiveauAlerte.CRITIQUE,
            statut=StatutAlerte.EN_ATTENTE,
            date_creation=datetime.now() - timedelta(hours=5),
            analyste_id=None,
            source_id=2
        ),
        Alerte(
            id=3, 
            titre="Ransomware en hausse", 
            description="Augmentation des attaques par ransomware ciblant les infrastructures critiques",
            niveau=NiveauAlerte.MOYEN,
            statut=StatutAlerte.REJETEE,
            date_creation=datetime.now() - timedelta(days=10),
            date_validation=datetime.now() - timedelta(days=9),
            analyste_id=2,
            source_id=3
        ),
        Alerte(
            id=4, 
            titre="Nouvelle campagne de malvertising", 
            description="Des publicités malveillantes ont été détectées sur plusieurs sites populaires",
            niveau=NiveauAlerte.FAIBLE,
            statut=StatutAlerte.EN_ATTENTE,
            date_creation=datetime.now() - timedelta(days=1),
            analyste_id=None,
            source_id=1
        )
    ]      
    alertes_db.extend([
        Alerte(
            id=3,
            titre="Tentative d'intrusion SSH",
            description="Multiples tentatives de connexion SSH depuis des IPs suspectes",
            niveau=NiveauAlerte.MOYEN,
            statut=StatutAlerte.VALIDEE,
            date_creation=datetime.now() - timedelta(days=7),
            date_validation=datetime.now() - timedelta(days=6),
            analyste_id=2,
            source_id=1
        ),
        Alerte(
            id=4,
            titre="Vulnérabilité Apache",
            description="Nouvelle vulnérabilité détectée dans votre Apache HTTP Server",
            niveau=NiveauAlerte.FAIBLE,
            statut=StatutAlerte.EN_ATTENTE,
            date_creation=datetime.now() - timedelta(days=3),
            analyste_id=None,
            source_id=2
        )
    ])
    
    
    # Rapports
    rapports_db = [
        Rapport(
            id=1,
            titre="Rapport de sécurité mensuel",
            periode_debut=datetime.now() - timedelta(days=30),
            periode_fin=datetime.now(),
            date_generation=datetime.now() - timedelta(days=1),
            analyste_id=2,
            contenu="Analyse complète des menaces du mois dernier...",
            valide=True
        ),
        Rapport(
            id=2,
            titre="Rapport sur incidents serveur Apache HTTP",
            periode_debut=datetime.now() - timedelta(days=90),
            periode_fin=datetime.now() - timedelta(days=60),
            date_generation=datetime.now() - timedelta(days=59),
            analyste_id=4,
            contenu="Résumé des incidents de sécurité survenus sur les serveur Apache HTTP: intrusion...",
            valide=True
        ),
        Rapport(
            id=3,
            titre="AUTO -- Rapport trimestriel de sécurité",
            periode_debut=datetime.now() - timedelta(days=90),
            periode_fin=datetime.now(),
            date_generation=datetime.now() - timedelta(days=2),
            analyste_id=2,
            contenu="Résumé des menaces et incidents de sécurité du trimestre...",
            valide=False
        ),
        Rapport(
            id=4,
            titre="Demande de rapport d'analyse des alertes critiques",
            periode_debut=datetime.now() - timedelta(days=60),
            periode_fin=datetime.now() - timedelta(days=30),
            date_generation=datetime.now() - timedelta(days=29),
            analyste_id=2,
            contenu="Voici l'analyse détaillée des alertes critiques au cours du mois dernier...",
            valide=True
        ),
        Rapport(
            id=5,
            titre="Rapport d'incident de sécurité - Phishing",
            periode_debut=datetime.now() - timedelta(days=15),
            periode_fin=datetime.now() - timedelta(days=10),
            date_generation=datetime.now() - timedelta(days=9),
            analyste_id=2,
            contenu="Analyse de l'incident de phishing détecté la semaine dernière...",
            valide=False
        )
    ]

# Middleware pour vérifier l'authentification
async def get_utilisateur_actuel(request: Request):
    if 'utilisateur_id' in request.session:
        user_id = request.session['utilisateur_id']
        for user in utilisateurs_db:
            if user.id == user_id:
                return user
    return None

# Routes principales
@app.get("/", response_class=HTMLResponse)
async def page_accueil(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login")
async def login(request: Request, email: str = Form(...)):
    # Simulation de connexion
    for user in utilisateurs_db:
        if user.email == email:
            request.session['utilisateur_id'] = user.id
            return RedirectResponse(url="/dashboard", status_code=303)
    
    raise HTTPException(status_code=401, detail="Email non reconnu")

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request, utilisateur: Utilisateur = Depends(get_utilisateur_actuel)):
    if not utilisateur:
        return RedirectResponse(url="/")
    
    # Statistiques pour le dashboard
    stats = {
        "total_alertes": len(alertes_db),
        "alertes_en_attente": len([a for a in alertes_db if a.statut == StatutAlerte.EN_ATTENTE]),
        "alertes_critiques": len([a for a in alertes_db if a.niveau == NiveauAlerte.CRITIQUE]),
        "rapports_generes": len(rapports_db)
    }
    
    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "utilisateur": utilisateur,
        "stats": stats,
        "alertes_recentes": alertes_db[:5]
    })

@app.get("/alertes", response_class=HTMLResponse)
async def page_alertes(request: Request, utilisateur: Utilisateur = Depends(get_utilisateur_actuel)):
    if not utilisateur:
        return RedirectResponse(url="/")
    
    return templates.TemplateResponse("alertes.html", {
        "request": request,
        "utilisateur": utilisateur,
        "alertes": alertes_db,
        "sources": sources_db
    })

@app.get("/rapports", response_class=HTMLResponse)
async def page_rapports(request: Request, utilisateur: Utilisateur = Depends(get_utilisateur_actuel)):
    if not utilisateur:
        return RedirectResponse(url="/")
    
    return templates.TemplateResponse("rapports.html", {
        "request": request,
        "utilisateur": utilisateur,
        "rapports": rapports_db
    })

# API endpoints
@app.post("/api/alertes")
async def creer_alerte(alerte: AlerteCreate):
    nouvelle_alerte = Alerte(
        id=len(alertes_db) + 1,
        titre=alerte.titre,
        description=alerte.description,
        niveau=alerte.niveau,
        date_creation=datetime.now(),
        source_id=alerte.source_id
    )
    alertes_db.append(nouvelle_alerte)
    return nouvelle_alerte

@app.post("/api/alertes/{alerte_id}/valider")
async def valider_alerte(alerte_id: int, analyste_id: int):
    for alerte in alertes_db:
        if alerte.id == alerte_id:
            alerte.statut = StatutAlerte.VALIDEE
            alerte.date_validation = datetime.now()
            alerte.analyste_id = analyste_id
            return alerte
    raise HTTPException(status_code=404, detail="Alerte non trouvée")

@app.post("/api/rapports")
async def creer_rapport(rapport: RapportCreate):
    nouveau_rapport = Rapport(
        id=len(rapports_db) + 1,
        titre=rapport.titre,
        periode_debut=rapport.periode_debut,
        periode_fin=rapport.periode_fin,
        date_generation=datetime.now(),
        analyste_id=rapport.analyste_id,
        contenu=f"Rapport généré automatiquement pour la période {rapport.periode_debut} à {rapport.periode_fin}"
    )
    rapports_db.append(nouveau_rapport)
    return nouveau_rapport

@app.get("/api/stats")
async def get_stats():
    # Calculer les statistiques détaillées
    alertes_faibles = len([a for a in alertes_db if a.niveau == NiveauAlerte.FAIBLE])
    alertes_moyennes = len([a for a in alertes_db if a.niveau == NiveauAlerte.MOYEN])
    alertes_elevees = len([a for a in alertes_db if a.niveau == NiveauAlerte.ELEVE])
    alertes_validees = len([a for a in alertes_db if a.statut == StatutAlerte.VALIDEE])
    alertes_rejetees = len([a for a in alertes_db if a.statut == StatutAlerte.REJETEE])
    
    return {
        "total_alertes": len(alertes_db),
        "alertes_en_attente": len([a for a in alertes_db if a.statut == StatutAlerte.EN_ATTENTE]),
        "alertes_critiques": len([a for a in alertes_db if a.niveau == NiveauAlerte.CRITIQUE]),
        "rapports_generes": len(rapports_db),
        "alertes_faibles": alertes_faibles,
        "alertes_moyennes": alertes_moyennes,
        "alertes_elevees": alertes_elevees,
        "alertes_validees": alertes_validees,
        "alertes_rejetees": alertes_rejetees
    }

@app.get("/logout")
async def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/")

# Initialiser les données au démarrage
@app.on_event("startup")
async def startup_event():
    initialiser_donnees_test()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)