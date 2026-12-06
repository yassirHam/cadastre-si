# Guide de modélisation MEGA HOPEX — Projet GUSI AUAH (Livrable L5)

Ce document traduit l'ensemble des schémas attendus pour le projet (`L5 : Modèles sources + exports PDF`) en objets, diagrammes et vues natifs de **MEGA HOPEX** (V5 / Aquila), en respectant strictement les conventions de nommage du cours de Pr. Redouan ABAKOUY.

---

## 1. Correspondance Volets du projet ↔ Modules & Diagrammes MEGA HOPEX

| Volet | Livrable schéma (L5) | Module MEGA HOPEX | Type de diagramme / objet HOPEX |
|---|---|---|---|
| **A — Cadrage** | Carte des parties prenantes & Organisation AUAH | **HOPEX Business Architecture (BPA)** | *Org-Chart* (Organigramme AUAH : Direction, DAAF, DET, DGUR, Service IT) + *Stakeholder Map* / *Enterprise Context Diagram* |
| **B — As-Is (Métier)** | Carte des capacités métier & 2+ processus BPMN | **HOPEX Business Process Analysis (BPA)** | *Business Capability Map* (hiérarchique : Planification, Gestion Urbaine, Foncier/Topo, Juridique, Support, Pilotage) + *BPMN 2.0 Process Diagram* (au moins 2 processus clés : `P_Instruction_Autorisations` et `P_Note_Renseignement`) |
| **B — As-Is (Applicatif & Flux)** | Cartographie applicative As-Is & Matrice App × App | **HOPEX IT Architecture (ITA)** | *Application Environment Diagram* (ou *Application Architecture Diagram*) + *Application Exchange Matrix* (export Excel/PDF) + *Application × Business Process Matrix* |
| **B — As-Is (Données)** | Modèle conceptuel / Objets métier & Données maîtres | **HOPEX Data Governance / Architecture** | *Conceptual Data Diagram* / *Business Data Map* (Dossier, Parcelle/Titre foncier, Document d'urbanisme, Usager, Infraction, Étude) |
| **B — As-Is (Technique)** | Architecture technique As-Is (On-Premise) | **HOPEX IT Architecture (ITA)** | *Technical Infrastructure Diagram* / *Deployment Diagram* (Serveurs locaux non normés, postes 46 fixes / 7 portables, réseau, absence PRA) |
| **C — Diagnostic** | Matrice TIME du portefeuille applicatif | **HOPEX IT Portfolio Management (ITPM)** | *Application Portfolio Bubble Chart / Quadrant (TIME)* : Axe X = Qualité technique (1–5), Axe Y = Valeur métier (1–5), Taille = Coût/Criticité, Couleur = Décision TIME |
| **D — To-Be (Fonctionnel)** | Plan d'Occupation des Sols (POS) — Zonage 6 zones | **HOPEX Enterprise Architecture (EA) / ITA** | *City Planning Diagram (Plan d'Occupation des Sols)* : 6 Zones (`Échange`, `Opération`, `Référentiel`, `Ressources`, `Décisionnelle`, `Pilotage`) → Quartiers → Îlots |
| **D — To-Be (Applicatif & Données)** | Architecture cible To-Be (API/Bus, Référentiel foncier, SIG, GED, BI, IAM) | **HOPEX IT Architecture (ITA)** | *Application Architecture Diagram (To-Be)* + *Data Flow Diagram* montrant le Bus/API Gateway (couplage faible `n` liaisons vs `n(n-1)/2`) et l'interface ROKHAS / TAAMIR / ANCFCC |
| **D — To-Be (Technique)** | Architecture technique cible (Cloud souverain mutualisé + PRA) | **HOPEX IT Architecture (ITA)** | *Technical Infrastructure Diagram (To-Be)* : Cloud souverain DGSSI, DMZ, IAM/SSO, Sauvegarde/PRA distant, Réseau sécurisé |
| **E — SDSI** | Analyse d'écarts, 6R & Feuille de route 3–5 ans | **HOPEX IT Transformation / ITPM** | *Application Roadmap / Gantt* (Vagues V1→V4, jalons, dépendances entre lots, cycle de vie `Retire/Replace/Refactor/Replatform/Rehost/Retain`) |

---

## 2. Structure du référentiel MEGA HOPEX (Espace de travail)

Créer un seul référentiel/projet nommé **`GUSI_AU_AUAH_2026`** organisé en dossiers :
1. `01_Cadrage_Organisation` (Org-Units AUAH + Réseau AU + Acteurs externes)
2. `02_AsIs_Metier` (Capacités + Processus BPMN)
3. `03_AsIs_Applicatif_Donnees_Tech` (Applications, Flux, Données, Infrastructure)
4. `04_Diagnostic_TIME` (Assessments, Scoring Valeur/Qualité/Risque/Coût, Quadrant TIME)
5. `05_ToBe_Urbanisation` (POS 6 zones, Principes, Architecture cible par couche)
6. `06_Trajectoire_SDSI` (Lots/Projets, Stratégies 6R, Roadmap par vagues)

---

## 3. Conventions de nommage à saisir dans HOPEX

Conformément au cours de Pr. ABAKOUY (`Cours Cartographie`, pp. 104–105) :
- **Applications** : `[Domaine]_[Fonction]_[Nom]`
  - Domaines adaptés aux AU : `URB` (Gestion Urbaine), `PLN` (Planification), `SIG` (Géomatique/Foncier), `EXG` (Échanges/E-Services), `SUP` (Support Admin/Fin/RH), `DEC` (Décisionnel/Veille), `SOC` (Socle Technique/Sécurité).
  - Exemples : `URB_Instruction_Rokhas`, `SIG_BDU_ArcGIS`, `EXG_Portail_AUAH`, `EXG_Reclamation_Chikaya`, `SUP_Courrier_GEC`, `SOC_IAM_Keycloak` (To-Be).
- **Flux applicatifs** : `[AppSource]_vers_[AppCible]_[Objet]`
  - Exemple As-Is : `URB_Instruction_Rokhas_vers_URB_Suivi_Dossier [MANUEL]`
  - Exemple To-Be : `URB_Instruction_Rokhas_vers_SOC_APIGW_Dossier [REST]`
- **Serveurs** : `[Env][Domaine][Type][Num]`
  - Exemple : `PRDSIGDB01`, `PRDAPPWB01`, `PRDSOCAM01`.
- **Statuts de cycle de vie (champ HOPEX `Lifecycle State`)** : `CONCEPTION`, `PRODUCTION`, `MAINTENANCE`, `OBSOLÈTE`, `DÉCOMMISSIONNÉ`.
- **Propriétés obligatoires par Application dans HOPEX** :
  - `Code`, `Nom`, `Famille`, `Propriétaire Métier (Data/Process Owner)`, `Responsable IT`, `Mode hébergement`, `Éditeur / Interne`, `Criticité (1-4)`, `Valeur Métier (1-5)`, `Qualité Technique (1-5)`, `Risque (1-5)`, `Coût annuel estimé (kMAD)`, `Classement TIME`, `Stratégie 6R`.

---

## 4. Export et livrable L5

Pour chaque diagramme produit dans MEGA HOPEX :
1. Exporter le **modèle source** (`.mgr` / package HOPEX `.mgl` ou export ArchiMate/XML/CSV).
2. Exporter chaque diagramme en **PDF haute résolution** + PNG (pour intégration directe dans le rapport Word/PDF consolidé L1–L4).
3. Exporter les **matrices** (Applications × Processus, Applications × Applications, Portefeuille TIME & 6R) au format `.xlsx` et `.pdf`.
4. Maintenir un **code couleur cohérent** sur tous les schémas :
   - Vert = `Investir` / `To-Be cible`
   - Orange = `Migrer` / `Flux manuel ou semi-automatique`
   - Bleu = `Tolérer` / `Socle mutualisé réseau`
   - Rouge = `Éliminer` / `Point de rupture ou risque critique`
