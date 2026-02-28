# RAPPORT DE PROJET : PLATEFORME DE CYBERVEILLE CYBERNÉTIQUE ET CYBERSURVEILLANCE

---

## INFORMATIONS INSTITUTIONNELLES

| Information | Détail |
|-------------|--------|
| **Établissement** | UNIVERSITÉ NUMÉRIQUE CHEIKH HAMIDOU KANE |
| **Programme** | Master 1 Système Réseau & Infrastructure Virtuelle (SRIV) |
| **Module** | Programmation Orientée Objet (POO) |
| **Année Académique** | 2023-2024 |

---

## ÉQUIPE DE PROJET - GROUPE 3

### Membres du Groupe

1. **Sidy DIAGNE**
   - Email: sidy.diagne@unchk.edu.sn

2. **Seckou DIEBATE**
   - Email: seckou.diebate@unchk.edu.sn

3. **Modou DIOUF**
   - Email: modou.diouf14@unchk.edu.sn

4. **Dome FAYE**
   - Email: dome.faye@unchk.edu.sn

5. **Coumba NGOM**
   - Email: coumba.ngom3@unchk.edu.sn

6. **Ibrahima Khalil SECK**
   - Email: ibrahimakhalil.seck@unchk.edu.sn

---

## TABLE DES MATIÈRES

1. [Introduction](#introduction)
2. [Présentation Générale du Projet](#présentation-générale-du-projet)
3. [Objectifs](#objectifs)
4. [Contexte et Enjeux](#contexte-et-enjeux)
5. [Architecture Générale](#architecture-générale)
6. [Modèle Conceptuel](#modèle-conceptuel)
7. [Schéma Relationnel](#schéma-relationnel)
8. [Modèles de Données](#modèles-de-données)
9. [Fonctionnalités Principales](#fonctionnalités-principales)
10. [Stack Technologique](#stack-technologique)
11. [Structure du Projet](#structure-du-projet)
12. [Conclusion](#conclusion)

---

## 1. INTRODUCTION

La cybersurveillance et la cyberveille sont devenues des éléments critiques dans la stratégie de sécurité informatique des Petites et Moyennes Entreprises (PME). Face aux menaces croissantes en ligne, la nécessité d'une plateforme centralisée et efficace pour surveiller, analyser et gérer les alertes de sécurité est primordiale.

Ce rapport documente le développement d'une **Plateforme de Cyberveille Cybernétique et Cybersurveillance** dans le cadre du module Programmation Orientée Objet du Master 1 Système Réseau & Infrastructure Virtuelle. Le projet met en avant les principes fondamentaux de la POO et son application pratique à une solution informatique réelle.

---

## 2. PRÉSENTATION GÉNÉRALE DU PROJET

### Vue d'Ensemble

La **Plateforme de Cyberveille Cybernétique et Cybersurveillance** est une application web complète conçue pour permettre aux organisations de :

- **Monitorer** les menaces de sécurité en temps réel
- **Collecter** des informations provenant de multiples sources
- **Analyser** les alertes de sécurité avec un système de classification
- **Générer** des rapports détaillés sur la posture de sécurité
- **Gérer** les utilisateurs et les rôles d'accès

### Concept Clé

L'application implémente un système complet de gestion des alertes et des rapports de sécurité, permettant une surv eillance proactive des menaces informatiques et une réponse rapide aux incidents de sécurité.

---

## 3. OBJECTIFS

### Objectifs Pédagogiques

1. **Appliquer les principes de la POO** dans la conception et le développement d'une application complète
2. **Maîtriser les design patterns** (MVC, Pydantic Models)
3. **Gérer les relations entre classes et entités**
4. **Implémenter une architecture modulaire et maintenable**

### Objectifs Fonctionnels

1. **Authentification et gestion des utilisateurs** avec contrôle d'accès basé sur les rôles
2. **Gestion des sources de menaces** et de surveillance
3. **Création et validation des alertes** de sécurité
4. **Génération de rapports** périodiques et à la demande
5. **Interface utilisateur intuitive** pour tous les niveaux d'utilisateurs

---

## 4. CONTEXTE ET ENJEUX

### Contexte

Dans l'environnement numérique actuel, les PME font face à des menaces de sécurité sophistiquées sans disposer toujours des ressources pour mettre en place une veille de sécurité efficace. Une solution centralisée et accessible est essentielle.

### Enjeux Principaux

- **Sécurité des données** : Protection des informations sensibles de l'organisation
- **Conformité** : Respect des normes et réglementations (ISO 27001, etc.)
- **Efficacité** : Réduction du temps de réaction face aux incidents
- **Traçabilité** : Maintien d'un audit complet des activités de sécurité

---

## 5. ARCHITECTURE GÉNÉRALE

### Architecture en Couches

L'application suit une architecture MVC (Modèle-Vue-Contrôleur) :

```
┌─────────────────────────────────────┐
│     Couche Présentation (Frontend)  │
│     - HTML/CSS/JavaScript           │
│     - Templates Jinja2              │
└─────────────────────────────────────┘
           ↓
┌─────────────────────────────────────┐
│     Couche Application (Backend)    │
│     - Flask / FastAPI               │
│     - Routeurs et Contrôleurs       │
└─────────────────────────────────────┘
           ↓
┌─────────────────────────────────────┐
│     Couche Métier (Services)        │
│     - Logique applicative           │
│     - Validations                   │
└─────────────────────────────────────┘
           ↓
┌─────────────────────────────────────┐
│     Couche Données (Models)         │
│     - Entités métier (POO)          │
│     - Pydantic Models               │
└─────────────────────────────────────┘
           ↓
┌─────────────────────────────────────┐
│     Couche Persistance              │
│     - Database                      │
└─────────────────────────────────────┘
```

---

## 6. MODÈLE CONCEPTUEL

### 6.1 Diagramme de Classes (UML)

```
┌─────────────────────────────┐
│      UtilisateurS           │
├─────────────────────────────┤
│ - id: int                   │
│ - nom: str                  │
│ - email: str                │
│ - role: RoleUtilisateur     │
│ - actif: bool               │
├─────────────────────────────┤
│ + authentifier(): bool      │
│ + valider_alerte(): void    │
│ + generer_rapport(): void   │
└─────────────────────────────┘
         △            △
         │            │
    ┌────┴────────────┤
    │                 │
┌────────────────┐    │
│ ADMINISTRATEUR │    ANALYSTE
│   EMPLOYE      │
└────────────────┘
```

### 6.2 Entités Principales et Leurs Responsabilités

#### **Utilisateur**
- **Attributs** : id, nom, email, role, actif
- **Responsabilités** : 
  - Représenter un utilisateur du système
  - Gérer l'authentification
  - Maintenir les informations de profil
- **Rôles** : ADMINISTRATEUR, ANALYSTE, EMPLOYE

#### **Source**
- **Attributs** : id, nom, url, type_source, actif
- **Responsabilités** :
  - Identifier les sources de veille (flux RSS, APIs, etc.)
  - Maintenir les paramètres de connexion
  - Gérer l'activation/désactivation des sources

#### **Alerte**
- **Attributs** : id, titre, description, niveau, statut, date_création, date_validation, analyste_id, source_id
- **Responsabilités** :
  - Représenter une menace ou anomalie détectée
  - Classifier les alertes par niveau de sévérité
  - Maintenir l'état de validation
- **Niveaux** : FAIBLE, MOYEN, ÉLEVÉ, CRITIQUE
- **Statuts** : EN_ATTENTE, VALIDÉE, REJETÉE

#### **DemandeRapport**
- **Attributs** : id, titre, type_rapport, période_début, période_fin, date_demande, demandeur_id, statut, priorité, description, rapport_id
- **Responsabilités** :
  - Gérer les demandes de rapports
  - Suivre l'état de génération rapports
  - Associer les rapports aux demandes
- **Types** : SÉCURITÉ, PERFORMANCE, CONFORMITÉ, AUDIT, INCIDENT
- **Statuts** : EN_ATTENTE, EN_COURS, TERMINÉE, ANNULÉE

#### **Rapport**
- **Attributs** : id, titre, période_début, période_fin, date_génération, analyste_id, contenu, validé
- **Responsabilités** :
  - Synthétiser les données de veille sur une période
  - Documenter les analyses et recommandations
  - Maintenir l'historique des rapports

---

## 7. SCHÉMA RELATIONNEL

### 7.1 Diagramme Entité-Association

```
                        ┌────────────────────┐
                        │   UTILISATEURS     │
                        ├────────────────────┤
                        │ ⭳ id (PK)          │
                        │ nom                │
                        │ email (UNIQUE)     │
                        │ role               │
                        │ actif              │
                        └────────────────────┘
                                 △
                    ┌────────────┼────────────┐
                    │            │            │
                    │(1,N)    (1,N)       (1,N)
                    │            │            │
          ┌──────────────────┐  │  ┌─────────────────────┐
          │     ALERTES      │  │  │ DEMANDES_RAPPORT    │
          ├──────────────────┤  │  ├─────────────────────┤
          │ ⭳ id (PK)        │  │  │ ⭳ id (PK)           │
          │ titre            │  │  │ titre               │
          │ description      │  │  │ type_rapport        │
          │ niveau           │  │  │ periode_debut       │
          │ statut           │  │  │ periode_fin         │
          │ date_creation    │  │  │ date_demande        │
          │ date_validation  │  │  │ statut              │
          │ analyste_id (FK) ├──┘  │ priorite            │
          │ source_id (FK) ──┐     │ description         │
          │                  │     │ demandeur_id (FK)───┘
          └──────────────────┘     │ rapport_id (FK)
                    △              └─────────────────────┘
                    │                        △
                    │(1,N)              (1,N)│(1,1)
                    │                        │
          ┌─────────────────────┐    ┌──────────────┐
          │     SOURCES         │    │   RAPPORTS   │
          ├─────────────────────┤    ├──────────────┤
          │ ⭳ id (PK)           │    │ ⭳ id (PK)    │
          │ nom                 │    │ titre        │
          │ url                 │    │ periode_debut│
          │ type_source         │    │ periode_fin  │
          │ actif               │    │ date_generat.│
          └─────────────────────┘    │ analyste_id  │
                                    │ contenu      │
                                    │ valide       │
                                    └──────────────┘
```

### 7.2 Relations Entre Entités

#### **Utilisateur - Alerte (1:N)**
- Un utilisateur (ANALYSTE) peut valider **plusieurs alertes**
- Chaque alerte est validée par **au maximum un** utilisateur
- Relation optionnelle : validation non obligatoire

#### **Source - Alerte (1:N)**
- Une source génère **plusieurs alertes**
- Chaque alerte provient d'**une source** (obligatoire)
- Relation obligatoire des deux côtés

#### **Utilisateur - DemandeRapport (1:N)**
- Un utilisateur peut faire **plusieurs demandes de rapport**
- Chaque demande est faite par **un utilisateur**
- Relation obligatoire

#### **DemandeRapport - Rapport (1:1)**
- Une demande de rapport génère **un rapport** maximum
- Un rapport provient d'**une demande** maximum
- Relation optionnelle

#### **Utilisateur - Rapport (1:N)**
- Un analyste génère **plusieurs rapports**
- Chaque rapport est généré par **un analyste**
- Relation obligatoire

### 7.3 Clés et Contraintes

| Entité | Clé Primaire | Clés Étrangères | Contraintes |
|--------|------------|-----------------|-------------|
| **UTILISATEURS** | id | - | email UNIQUE, actif DEFAULT TRUE |
| **SOURCES** | id | - | actif DEFAULT TRUE |
| **ALERTES** | id | analyste_id, source_id | source_id NOT NULL |
| **DEMANDES_RAPPORT** | id | demandeur_id, rapport_id | demandeur_id NOT NULL |
| **RAPPORTS** | id | analyste_id | analyste_id NOT NULL |

---

## 8. MODÈLES DE DONNÉES

### 8.1 Classe RoleUtilisateur (Enum)

```python
class RoleUtilisateur(str, Enum):
    ADMINISTRATEUR = "administrateur"  # Gestion système complète
    ANALYSTE = "analyste"              # Analyse et validation d'alertes
    EMPLOYE = "employe"                # Accès consultation simple
```

### 8.2 Classe Utilisateur

```python
class Utilisateur(BaseModel):
    id: Optional[int] = None
    nom: str
    email: str
    role: RoleUtilisateur
    actif: bool = True
    
    class Config:
        from_attributes = True
```

**Responsabilités** :
- Authentification des utilisateurs
- Contrôle d'accès selon le rôle
- Validation des alertes (pour les analystes)
- Génération de rapports

### 8.3 Classe Source

```python
class Source(BaseModel):
    id: Optional[int] = None
    nom: str
    url: str
    type_source: str
    actif: bool = True
    
    class Config:
        from_attributes = True
```

**Types de sources** : RSS, API, Scan de vulnérabilité, Intelligence artificielle, Monitoring réseau

### 8.4 Classe NiveauAlerte & StatutAlerte (Enums)

```python
class NiveauAlerte(str, Enum):
    FAIBLE = "faible"
    MOYEN = "moyen"
    ELEVE = "élevé"
    CRITIQUE = "critique"

class StatutAlerte(str, Enum):
    EN_ATTENTE = "en_attente"
    VALIDEE = "validée"
    REJETEE = "rejetée"
```

### 8.5 Classe Alerte

```python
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
```

**Cycle de vie d'une alerte** :
1. Création (EN_ATTENTE)
2. Validation par analyste (VALIDÉE ou REJETÉE)
3. Archivage ou suppression

### 8.6 Classe TypeRapport & StatutDemande (Enums)

```python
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
```

### 8.7 Classe DemandeRapport

```python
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
```

### 8.8 Classe Rapport

```python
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
```

---

## 9. FONCTIONNALITÉS PRINCIPALES

### 9.1 Gestion des Utilisateurs

- ✅ **Authentification** : Connexion sécurisée avec email et mot de passe
- ✅ **Profil utilisateur** : Consultation et modification des données personnelles
- ✅ **Gestion des rôles** : Attribution de droits selon le poste
  - **Administrateur** : Accès complet au système, gestion des utilisateurs
  - **Analyste** : Validation des alertes, génération de rapports
  - **Employé** : Consultation des alertes et rapports

### 9.2 Gestion des Sources de Veille

- ✅ **Création de sources** : Ajout de nouvelles sources de surveillance
- ✅ **Configuration des sources** : URL, type, paramètres
- ✅ **Activation/Désactivation** : Gestion du statut des sources
- ✅ **Suppression** : Archivage logique des sources obsolètes

### 9.3 Gestion des Alertes

- ✅ **Création d'alertes** : Génération automatique ou manuelle
- ✅ **Classification** : Assignation d'un niveau de sévérité
- ✅ **Validation** : Approche par les analystes
- ✅ **Dashboard d'alertes** : Vue synthétique et détaillée
- ✅ **Historique** : Conservation complète des alertes

### 9.4 Gestion des Rapports

- ✅ **Demande de rapport** : Requête avec paramètres
- ✅ **Génération** : Production de rapports synthétiques
- ✅ **Types de rapports** :
  - Rapports de sécurité (alertes par type/niveau)
  - Rapports de performance (temps réponse, effectivité)
  - Rapports de conformité (respect des normes)
  - Rapports d'audit (traçabilité des actions)
  - Rapports d'incident (analyse post-mortem)
- ✅ **Téléchargement** : Export des rapports (PDF, Excel)
- ✅ **Archivage** : Conservation des rapports générés

### 9.5 Interface Utilisateur

- ✅ **Dashboard** : Vue d'ensemble du pays de sécurité
- ✅ **Formulaires** : Saisie intuitive des données
- ✅ **Navigation** : Ergonomie optimisée
- ✅ **Responsivité** : Adaptation à tous les écrans

---

## 10. STACK TECHNOLOGIQUE

### Backend

| Composant | Technologie | Justification |
|-----------|-------------|--------------|
| **Langage** | Python 3.x | POO, flexibilité, large écosystème |
| **Framework Web** | Flask / FastAPI | Légèreté, performance, documentation riche |
| **Validation** | Pydantic | Typage fort, validation automatique |
| **ORM** | SQLAlchemy | Gestion élégante des base de données |
| **Authentification** | JWT / Sessions | Sécurité, statelessness |

### Frontend

| Composant | Technologie | Justification |
|-----------|-------------|--------------|
| **Markup** | HTML5 | Sémantique, accessibilité |
| **Styling** | CSS3 | Design moderne, responsive |
| **Interactivité** | JavaScript (Vanilla) | Légèreté, pas de dépendance |
| **Templates** | Jinja2 | Intégration native Flask |

### Base de Données

| Élément | Technologie | Justification |
|---------|------------|--------------|
| **SGBD** | SQLite / PostgreSQL | Flexible, scalable selon besoin |
| **Requêtes** | SQL natif / ORM | Performance et flexibilité |
| **Transactions** | ACID | Intégrité des données |

### Déploiement

- **Serveur applicatif** : Gunicorn / uWSGI
- **Proxy inverse** : Nginx
- **Certificats SSL** : Let's Encrypt
- **Conteneurisation** : Docker (optionnel)

---

## 11. STRUCTURE DU PROJET

```
projet_g3_poo_unchk_cyberveille/
│
├── Cyberveille_APP.py                 # Lanceur automatique
├── main.py                             # Point d'entrée application
│
├── models/                             # Modèles de données (POO)
│   ├── utilisateur.py                 # Classe Utilisateur
│   ├── source.py                      # Classe Source
│   ├── alerte.py                      # Classe Alerte
│   ├── demande_rapport.py             # Classe DemandeRapport
│   ├── rapport.py                     # Classe Rapport
│   └── __init__.py                    # Module initialization
│
├── static/                             # Fichiers statiques
│   ├── css/
│   │   └── style.css                  # Feuille de style main
│   └── js/
│       └── script.js                  # Scripts JavaScript
│
├── templates/                          # Templates Frontend
│   ├── base.html                      # Template de base
│   ├── login.html                     # Page de connexion
│   ├── dashboard.html                 # Tableau de bord principal
│   ├── rsi_dashboard.html             # Dashboard RSI spécifique
│   ├── alertes.html                   # Gestion des alertes
│   ├── rapports.html                  # Gestion des rapports
│   └── (autres templates)
│
├── conf.txt                            # Configuration générale
├── conf_command.txt                    # Dépendances (requirements)
│
└── README.md                           # Documentation
```

### Dépendances principales (conf_command.txt)

- flask
- flask-sqlalchemy
- pydantic
- python-dotenv
- cryptography
- jinja2

---

## 12. PROCESSUS DE DÉVELOPPEMENT

### Étapes de Réalisation

#### **Phase 1 : Analyse et Conception**
- ✅ Spécification des besoins
- ✅ Conception du modèle conceptuel
- ✅ Création du schéma relationnel
- ✅ Architecture en couches

#### **Phase 2 : Développement Backend**
- ✅ Implémentation des modèles (POO)
- ✅ Configuration de la base de données
- ✅ Développement des services métier
- ✅ Mise en place des API/routes

#### **Phase 3 : Développement Frontend**
- ✅ Création des templates HTML
- ✅ Styling CSS
- ✅ Scripts interactifs JavaScript
- ✅ Optimisation ergonomique

#### **Phase 4 : Intégration et Tests**
- ✅ Tests unitaires des modèles
- ✅ Tests d'intégration
- ✅ Tests de sécurité
- ✅ Démonstration fonctionnelle

#### **Phase 5 : Documentation et Déploiement**
- ✅ Documentation technique complète
- ✅ Guide utilisateur
- ✅ Préparation du déploiement
- ✅ Formation des utilisateurs

---

## 13. ASPECTS PÉDAGOGIQUES - PRINCIPES POO APPLIQUÉS

### 13.1 Héritage

Les différents rôles utilisateurs (`ADMINISTRATEUR`, `ANALYSTE`, `EMPLOYÉ`) illustrent le concept **polymorphisme** via les énumérations Enum.

### 13.2 Encapsulation

- Attributs privés dans les classes
- Propriétés pour l'accès encapsulé
- Validation des données dans les constructeurs

### 13.3 Abstraction

- Basemodel Pydantic offre l'abstraction des détails d'implémentation
- Interfaces cohérentes pour tous les modèles
- Séparation des préoccupations (Separation of Concerns)

### 13.4 Polymorphisme

- Énums pour les comportements alternatifs
- Méthodes virtuelles via les prototypes
- Interfaces implicites via le duck typing

### 13.5 Composition

- **Utilisateur ** compose les rôles
- **Alerte** compose la relation avec Source et Utilisateur
- **DemandeRapport** compose les rapports

### 13.6 Design Patterns

- **Singleton** : Connexion à la base de données
- **Factory** : Création des entités via Pydantic
- **Repository** : Accès aux données via ORM
- **MVC** : Séparation Modèle-Vue-Contrôleur

---

## 14. SÉCURITÉ

### Mesures Implémentées

1. **Authentification**
   - Validation Email/Mot de passe
   - Sessions sécurisées
   - JWT tokens (si applicable)

2. **Autorisation**
   - Contrôle d'accès basé sur les rôles (RBAC)
   - Vérification des permissions par route

3. **Données**
   - Validation des entrées utilisateur
   - Protection contre les injections SQL (ORM)
   - Chiffrement des mots de passe

4. **Transport**
   - HTTPS obligatoire
   - Certificats SSL valides
   - Headers de sécurité

---

## 15. CONCLUSION

La **Plateforme de Cyberveille Cybernétique et Cybersurveillance** démontre une application réussie des principes de la Programmation Orientée Objet à une solution informatique complète et pragmatique. 

### Réalisations Clés

✅ **Architecture solide** : Modèle en couches bien séparé
✅ **POO rigoureuse** : Application consciente des principes SOLID
✅ **Sécurité** : Implémentation des bonnes pratiques
✅ **Usabilité** : Interface intuitive et responsive
✅ **Scalabilité** : Code modulaire et extensible

### Perspectives Futures

1. **Court terme**
   - Intégration avec sources externes (APIs)
   - Alertes en temps réel via WebSocket
   - Exportation en PDF/Excel des rapports

2. **Moyen terme**
   - Machine Learning pour détection d'anomalies
   - Dashboard analytique avancée
   - Support multi-langues

3. **Long terme**
   - Déploiement cloud (AWS, Azure, GCP)
   - Microservices architecture
   - Haute disponibilité et disaster recovery

---

## 16. RÉFÉRENCES

### Ressources Utilisées

- **Python POO** : Documentation officielle Python
- **Flask** : Framework web Flask
- **SQLAlchemy** : ORM SQLAlchemy
- **Pydantic** : Validation de données Pydantic
- **Bootstrap** : Framework CSS
- **Standards de sécurité** : OWASP Top 10

### Livres et Articles Recommandés

1. "Clean Code" - Robert C. Martin
2. "Design Patterns" - Gang of Four
3. "The Pragmatic Programmer" - Hunt & Thomas
4. "Cybersecurity Essentials" - Charles V. Kaminsky

---

## ANNEXES

### A. Glossaire

| Terme | Définition |
|-------|-----------|
| **Alerte** | Notification d'une menace ou anomalie détectée |
| **Cyberveille** | Surveillance proactive des menaces informatiques |
| **Rapport** | Document synthétisant l'analyse de sécurité |
| **Source** | Collecteur d'informations (API, RSS, scan, etc.) |
| **RBAC** | Contrôle d'accès basé sur les rôles |
| **POO** | Programmation Orientée Objet |
| **MVCModel-Vue-Contrôleur** | Patron d'architecture logicielle |

### B. Codes de Couleur pour les Niveaux d'Alerte

| Niveau | Couleur | Signification |
|--------|---------|---------------|
| **FAIBLE** | 🟢 Vert | Problème mineur, action non urgente |
| **MOYEN** | 🟡 Jaune | Problème modéré, investigation recommandée |
| **ÉLEVÉ** | 🟠 Orange | Problème grave, action rapide nécessaire |
| **CRITIQUE** | 🔴 Rouge | Menace immédiate, escalade requise |

### C. Contacts et Support

Pour toute question concernant ce projet :

- **Groupe 3 - UNCHK SRIV**
- Année 2023-2024
- Module : Programmation Orientée Objet
- Encadrement : Mr. Khalifa SYLLA

---

**Rapport généré le: 28 février 2026**

**Version: 1.0**

*Ce rapport constitue un document pédagogique et technique complet pour la Plateforme de Cyberveille Cybernétique et Cybersurveillance - Projet POO du Groupe 3.*

---
