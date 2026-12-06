# Méthodologie et exigences — Pr. Redouan ABAKOUY (ENSAH, TDIA3–S5)

Synthèse opérationnelle issue de :
- `Cours_Gouvernance_Urbanisation - 17112026.pdf` (321 slides)
- `Cours Cartographie des Systèmes d'information ABAKOUY Redouan.pdf` (239 slides)
- `TD2_261020_160733.pdf`, `TD3.pdf`, `TD4_Urbanisation_Phases_Enonce.pdf`
- `Projet_GUSI_Urbanisation_SI_Agences_Urbaines.pdf`

---

## 1. Philosophie et attentes du professeur

1. **Pragmatisme et traçabilité factuelle** : ne jamais présenter une hypothèse comme un fait. Toute donnée non publique ou non vérifiée doit figurer dans un tableau dédié (`Hypothèse | Justification | À valider`).
2. **Cohérence inter-volets** : chaque phase produit des livrables réutilisés directement par la suivante (Phase 0 → Phase 1 → Phase 2 → Phase 3 → Phase 4, modèle TD4).
3. **Articulation indissociable** : *Cartographie* (« où en sommes-nous ? ») → *Urbanisation* (« où aller et comment ? ») → *Gouvernance* (« qui décide et comment piloter ? »). Une urbanisation sans gouvernance reste lettre morte.
4. **Ancrage marocain et secteur public** : montants en **kMAD / MDH**, conformité **Loi 09-08 (CNDP)**, **Loi 05-20 (DGSSI)**, **Loi 43-20** (services de confiance), **Loi 55-19** (simplification), **Loi 66-12** (contrôle urbanisme).
5. **Proportionnalité** : ne pas viser maturité 5 partout ; ne pas appliquer COBIT « à plat » (sélectionner selon les facteurs de conception) ; éviter la sur-modélisation et l'effet tunnel.

---

## 2. Cadres, formules et conventions imposés

### 2.1 Alignement stratégique (Volet C)
- **Modèle d'Henderson & Venkatraman (1993)** : 4 domaines (Stratégie métier, Infrastructure/processus org., Stratégie IT, Infrastructure/processus SI) et 2 cohérences (**Ajustement stratégique** externe↔interne ; **Intégration fonctionnelle** métier↔IT). Identifier explicitement quels domaines divergent et quelle cohérence manque.
- **6 défis SI** (Chap. 1) : Dette technique, Agilité, Cybersécurité, Conformité réglementaire, Alignement métier/SI, Transformation digitale.
- **Symptômes SI non urbanisé** (TD3 / Chap. 5) : silos, redondances, spaghetti d'interfaces (`n(n-1)/2` liaisons point-à-point vs `n` via bus/API), données dupliquées, ressaisies manuelles, SI fantôme (Shadow IT), applications obsolètes, dépendance aux personnes clés, absence de cartographie à jour.

### 2.2 Évaluation et scoring (Volets C, D, E)
- **Capacités métier (TD4 Ex 1.2)** : échelle 1 à 5 pour `Importance` et `Maturité`, calcul de `Écart = Importance − Maturité`. Identifier les capacités prioritaires (écart fort) et sur-dotées (écart négatif).
- **Matrice TIME (TD4 Ex 1.3 & Cours Chap. 6)** : notation 1 à 5 sur `Valeur métier` (seuil élevée : `≥ 4`) et `Qualité technique` (seuil bonne : `≥ 3`) + prise en compte Risque et Coût :
  - **Investir** : Valeur ≥ 4 et Qualité ≥ 3
  - **Migrer** : Valeur ≥ 4 et Qualité < 3
  - **Tolérer** : Valeur < 4 et Qualité ≥ 3
  - **Éliminer** : Valeur < 4 et Qualité < 3
- **Maturité SI (Volet C)** : échelle 1 à 5 sur 5 dimensions — *Stratégie, Gouvernance, Architecture, Données, Sécurité*.
- **Priorité de maturité (TD2 / Chap. 3)** : `Priorité = (Cible − Actuel) × Criticité` (criticité 1 à 3).
- **Comparaison des scénarios cibles (Volet D / TD4 Ex 2.3)** : au moins **3 scénarios** (ex. Fil de l'eau, Modernisation ciblée, Transformation complète) notés sur 5 selon des critères pondérés (*Alignement, Valeur, Coût, Risque, Faisabilité/Délai*), calcul transparent du score pondéré + **analyse de sensibilité** (variation des poids, ex. poids Coût augmenté).
- **Dossier économique (Volet E / TD4 Ex 3.3 / Chap. 6)** :
  - Comparaison au **coût de l'inaction** (dérive annuelle des coûts *Run*, ex. +5%/an).
  - TCO (Investissement CAPEX + Fonctionnement OPEX par vague), `ROI = ((Gains − Coûts) / Coûts) × 100`, `Délai de retour`, `VAN` si applicable.
  - Règle d'alerte : si `RUN ≥ 80% / BUILD ≤ 20%`, dette technique critique.

### 2.3 Architecture cible et règles d'urbanisme (Volet D)
- **5 vues obligatoires** : Métier, Fonctionnelle, Applicative, Données, Technique.
- **Zonage POS en 6 zones types (TD4 Ex 2.1 / Chap. 6)** :
  1. `Zone Échange` (unique — portails, API, prises du SI)
  2. `Zone Opération` (cœur de métier : Planification, Instruction, Foncier/Topographie)
  3. `Zone Référentiel` (unique — référentiel foncier/parcellaire, identités IAM, réglementaire)
  4. `Zone Ressources` (unique — RH, Budget/Finance, Marchés, GEC, Patrimoine)
  5. `Zone Décisionnelle` (unique — entrepôt de données, veille urbaine, gisement historisé)
  6. `Zone Pilotage` (unique — tableaux de bord, SMQ, audit, pilotage SDSI)
  - Reliées par un **Gestionnaire de flux / Bus d'échanges (ESB + API Gateway)**.
- **Hiérarchie stricte** : `SI → Zones → Quartiers → Îlots → Blocs applicatifs → Composants` (unicité : un îlot dans un seul quartier).
- **Principes d'architecture (format TOGAF, au moins 8)** : chaque principe comporte impérativement le trio **Énoncé | Justification | Implications**.
- **Règles d'urbanisme** : classées en **Interdiction / Limitation / Prescription** (inclure les 4 règles de base TD4 : autonomie des îlots, maître unique par donnée, passage par le gestionnaire de flux, authentification centralisée via annuaire/IAM + règles Loi 09-08 et Loi 05-20).
- **Stratégies par application — 6R (Volet E / TD4 Ex 3.1)** : *Retirer (Retire), Conserver (Retain), Réhéberger (Rehost), Replateformer (Replatform), Racheter/Remplacer (Repurchase/Replace), Refondre (Refactor)*.
- **Approche de bascule** : privilégier **Progressif par vagues** et **Étranglement (Strangler Pattern)** — éviter le Big Bang.

### 2.4 Conventions de nommage (Cours Cartographie, pp. 104–105)
- **Applications** : `[Domaine]_[Fonction]_[Type]` (ex. `URB_Instruction_Rokhas`, `SIG_BDU_ArcGIS`, `SUP_Compta_Odoo`).
- **Serveurs** : `[Env][Domaine][Type][Numéro]` (ex. `PRDSIGDB01`, `PRDAPPWB01`).
- **Flux** : `[AppSource]_vers_[AppCible]_[Objet]` (ex. `ROKHAS_vers_SIG_Emprise`).
- **Référentiels de valeurs** :
  - Cycle de vie : `CONCEPTION | PRODUCTION | MAINTENANCE | OBSOLÈTE | DÉCOMMISSIONNÉ`
  - Criticité : `CRITIQUE | IMPORTANT | STANDARD | FAIBLE`
  - Protocoles : `REST | SOAP | MQ | SFTP | JDBC | MANUEL | FICHIER`

### 2.5 Gouvernance (Volet F)
- **Max 4 instances** avec mandat écrit (Périmètre, Décisions, Composition, Fréquence) : Comité Stratégique SI, Comité d'Architecture (Cellule d'urbanisation / « permis de construire »), Comité de Projets, Cellule Sécurité & Conformité.
- **Matrice RACI** sur au moins 5 décisions clés — **strictement un seul `A` par ligne**.
- **Processus obligatoires** : 3 revues d'architecture (Cadrage, Conception, Avant MEP), gestion des **dérogations** (tracée, limitée dans le temps, plan de remboursement), mise à jour de la cartographie, suivi des bénéfices post-MEP.
- **Gouvernance des données** : Data Owner (métier), Data Steward (expert métier), Data Custodian (DSI), DPO/Correspondant CNDP, RSSI.

---

## 3. Livrables exigés par le cahier des charges (`Projet_GUSI`)

| N° | Livrable | Volets | Volume cible |
|---|---|---|---|
| **L1** | Fiche de cadrage | Volet A | 2 à 3 pages |
| **L2** | Rapport d'état des lieux et diagnostic | Volets B & C | 10 à 15 pages |
| **L3** | Dossier d'architecture cible et comparaison des scénarios | Volet D | 8 à 12 pages |
| **L4** | Schéma directeur du SI et gouvernance | Volets E & F | 15 à 20 pages |
| **L5** | Ensemble des schémas (modèles sources MEGA HOPEX + exports PDF) | Transversal | Modèles + PDF |
| **L6** | Présentation orale | Transversal | 20 min + 10 min Q&R |

Le rapport final consolidé (L1 à L4) doit totaliser **40 à 50 pages hors annexes**, incluant table des matières, liste des hypothèses, sources et annexes.

---

## 4. Pièges explicitement sanctionnés par le professeur

1. Présenter une hypothèse (ou un outil cible du rapport de l'an dernier) comme un fait existant vérifié.
2. Mettre plus d'un `A` (ou aucun `A`) sur une ligne de matrice RACI.
3. Proposer un seul scénario cible sans comparaison pondérée ni analyse de sensibilité.
4. Oublier la question de gouvernance réseau : **SI mutualisé vs local vs hybride** (socle commun + extensions locales).
5. Déconnecter la trajectoire des dépendances techniques et de l'enveloppe budgétaire (ou oublier le coût de l'inaction).
6. Confier toute la gouvernance à la DSI sans sponsor Direction ni propriétaires métier.
7. Omettre les lois marocaines **09-08 (CNDP)** et **05-20 (DGSSI/DNSSI)**.
