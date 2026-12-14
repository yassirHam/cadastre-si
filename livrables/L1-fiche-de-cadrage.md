# Livrable L1 — Fiche de Cadrage de la Démarche d'Urbanisation (Volet A)

**Projet** : Urbanisation du Système d'Information et Schéma Directeur des Agences Urbaines (Cas d'étude : Agence Urbaine d'Al Hoceima — AUAH)  
**Module** : Gouvernance et Urbanisation des Systèmes d'Information (ENSA Al Hoceima — Filière TDIA3)  
**Rôle** : Équipe d'architectes et de conseil en urbanisation mandatée par la Direction  
**Outil de modélisation** : MEGA HOPEX  

---

## 1. Contexte et constats déclencheurs

Les Agences Urbaines (AU) sont des établissements publics dotés de la personnalité morale et de l'autonomie financière, régis par le **Dahir portant loi n° 1-93-51** (10 septembre 1993) et placés sous la tutelle du **MATNUHPV** (29 AU hors Casablanca). Elles assurent la planification urbaine (SDAU, PA, PDAR, PZ), l'instruction des autorisations de construire/lotir/morceler, la délivrance des notes de renseignements urbanistiques (délai réglementaire maximal de 2 jours ouvrables / 48 h ouvrées, Décret n° 2-18-577) et l'assistance aux collectivités territoriales.

Le diagnostic national réalisé par **BROME / MATNUHPV (v6.1, avril 2024)** met en évidence une fragmentation structurelle du SI à l'échelle du réseau :
- Absence de stratégie digitale nationale et de **Schéma Directeur du SI (SDSI)** commun, entraînant la duplication d'initiatives locales (**70%** des AU développent ou acquièrent des modules isolés ; seules **31%** disposent d'un contrat de maintenance).
- Rupture d'interopérabilité avec les plateformes nationales : **ROKHAS (`rokhas.ma`)** n'offre aucune API vers les SI internes (obligeant à des ressaisies manuelles, avec un accès aux archives limité à 6 mois et aucun historique parcellaire), et **TAAMIR (`taamir.gov.ma`)** diffuse les PA uniquement en format Raster sans couche cadastrale.
- Fragilité technique et sécuritaire généralisée : **100%** des AU hébergent des serveurs en local sans salle machine conforme aux standards, seules **27%** disposent d'une sécurité complète (réseau/serveur/client) et **35%** n'ont pas de messagerie professionnelle.

À l'échelle de l'**Agence Urbaine d'Al Hoceima (AUAH)** — créée par le **Décret n° 2-03-221** (4 mai 2004), 50 collaborateurs, budget moyen de **40,44 MDH** (`40 435,0 kDH` sur 2019–2021, dont `20 664,73 kDH` de fonctionnement) pour un chiffre d'affaires propre de **1,01 MDH** (`1 008,05 kDH`, soit un taux de couverture par recettes propres calculé à **2,49 %** sur 2019–2021, contre **3 %** publié par BROME p. 25 — écart non expliqué, dernier rang national) et située en **zone à risque sismique élevé** (CAUA) — le diagnostic BROME (baseline de travail 2026 construite sur données historiques 2019–2022 publiées en avril 2024) révèle un contraste marquant :
- Une volonté directionnelle élevée (**Leadership & Stratégie : 74/100**) et une couverture SI métier déclarative de **90%** (manque le module E-Instruction),
- Mais une **maturité digitale globale de 49/100** (parmi les 7 derniers scores nationaux), tirée vers le bas par l'**Organisation et Culture digitale (29/100 — dernier rang sur 29 AU)**, l'**Innovation (30/100)**, la **Technologie (43/100)** et l'**Expérience client (44/100)**, avec un parc peu mobile (7 PC portables pour 50 agents).

Ce projet prolonge la cartographie SI réalisée l'année précédente pour passer de la **description de l'existant** à la **décision d'architecture**, la **planification (SDSI à 3–5 ans)** et la **gouvernance**.

---

## 2. Enjeux et objectifs d'urbanisation

### 2.1 Enjeux stratégiques
1. **Efficience opérationnelle et fin des silos** : éliminer les doubles saisies (notamment entre ROKHAS et le SI interne) et dématérialiser les parcours de bout en bout (Loi 55-19).
2. **Fiabilité de la donnée territoriale et foncière** : disposer d'un référentiel foncier/parcellaire unique et historisé (Lambert Maroc) couplé au SIG pour sécuriser la planification et l'instruction.
3. **Maîtrise des coûts et mutualisation réseau** : réduire la duplication des investissements entre les 29 AU et sécuriser la pérennité d'agences à faible taux de couverture propre comme l'AUAH (2,49 % calculé ; 3 % publié BROME).
4. **Conformité réglementaire et cyber-résilience** : garantir la conformité aux lois **09-08** (données personnelles / CNDP), **05-20** (cybersécurité / DGSSI), **43-20** (services de confiance) et **66-12** (repositionnement du contrôle des chantiers), tout en supprimant le risque lié à l'hébergement local non normé.
5. **Pilotage et montée en maturité culturelle** : outiller la décision par la donnée (veille urbaine, tableaux de bord) et combler le déficit de culture digitale à l'AUAH.

### 2.2 Objectifs d'urbanisation (précis, mesurables et datés)
| Code | Objectif d'urbanisation | Cible mesurable | Horizon |
|---|---|---|---|
| **OBJ-1** | Interopérabilité & fin des ressaisies | 100 % des flux critiques (ROKHAS, SIG, GED, Facturation) échangés via passerelle API/Bus d'intégration (0 ressaisie manuelle sur l'instruction) | Fin 2028 (Vague 2) |
| **OBJ-2** | Référentiel foncier & SIG intégré | 100 % des PA en format vecteur OGC (Lambert Maroc) reliés au référentiel parcellaire unique (BDU) et à la CAUA sismique avec historique des autorisations | Fin 2028 (Vague 2) |
| **OBJ-3** | Dématérialisation bout-en-bout | 100 % des 11 e-services bout-en-bout (vs 72,7 % soit 8/11 déclarés sur `auah.ma`) ; délai moyen Note de Renseignement **< 24h** (plafond RGC : 2 jours ouvrables / 48 h ouvrées, Décret 2-18-577) avec signature électronique Loi 43-20 | Fin 2029 (Vague 3) |
| **OBJ-4** | Sécurité, continuité et conformité | 100 % des traitements déclarés CNDP (Loi 09-08), hébergement en Cloud souverain conforme DGSSI (Loi 05-20), RTO ≤ 4h / RPO ≤ 1h sur les services critiques | Fin 2028 (Vague 2) |
| **OBJ-5** | Gouvernance et acculturation | 4 instances de gouvernance actives, 100 % des nouveaux projets soumis au « permis de construire » d'architecture, score Culture Digitale AUAH porté de 29 à **≥ 65/100** (jalons : 45 en V1, 55 en V3), ratio BUILD/RUN 35 % / 65 % | Fin 2030 (Vague 4) |

---

## 3. Périmètre de la démarche

### 3.1 Approche à deux niveaux
| Niveau | Contenu inclus (*In-Scope*) | Finalité |
|---|---|---|
| **Niveau 1 : Socle commun (Réseau des 29 AU)** | Missions réglementaires (Dahir 1-93-51, Lois 12-90, 25-90, 66-12), 14 processus métiers normalisés (BROME), familles d'applications communes, plateformes nationales (`ROKHAS`, `TAAMIR`, `Chikaya`), conformité (09-08, 05-20, 43-20), comparaison des modèles d'organisation (**Mutualisé vs Local vs Hybride**). | Définir un socle mutualisable (*« développer une fois, déployer partout »*) et la gouvernance réseau. |
| **Niveau 2 : Cas d'étude approfondi (AUAH)** | Organisation complète (Décret 2-03-221 : Direction, DAAF, DET, DGUR, Service Informatique), état des lieux détaillé 5 vues (Métier, Fonctionnelle, Applicative, Données, Technique), diagnostic, portefeuille TIME, 6R, feuille de route et chiffrage kMAD. | Ancrer la démarche sur un cas réel concret incluant les spécificités locales (risque sismique / CAUA, faible autonomie financière). |

### 3.2 Hors périmètre (*Out-of-Scope*)
- **Agence Urbaine de Casablanca** (régime juridique distinct sous tutelle du Ministère de l'Intérieur).
- **Développement logiciel effectif et passation des marchés** (le projet produit le SDSI, les dossiers d'architecture et les modèles MEGA HOPEX, pas le code source).
- **Refonte juridique du statut du personnel des AU** et réorganisation ministérielle globale (traités comme contraintes externes et leviers de recommandation, non comme livrables directs du SI).
- **Équipements bureautiques non critiques** (imprimantes individuelles, consommables) hors politique de mobilité et de sécurité des postes.

### 3.3 Question centrale de gouvernance réseau
La démarche comparera de manière argumentée trois modèles cibles (Volet E) :
1. **SI 100% mutualisé** (porté centralement par le MATNUHPV sur le modèle ROKHAS/MAJALISS),
2. **SI propre à chaque agence** (statu quo autonome),
3. **Modèle hybride** (socle applicatif, Cloud souverain, API et référentiels mutualisés + extensions paramétrables pour les spécificités territoriales telles que la CAUA d'Al Hoceima).

---

## 4. Hypothèses de travail et contraintes

### 4.1 Hypothèses structurantes (à valider avec la Direction)
| ID | Hypothèse | Justification | Statut |
|---|---|---|---|
| **H-01** | Les données chiffrées du rapport BROME (2022–2024) reflètent la situation de départ de l'AUAH (50 agents, budget 40,44 MDH, maturité 49/100). | Source officielle la plus récente commanditée par le MATNUHPV, bien que déclarative. | À valider |
| **H-02** | Les composants d'architecture avancés cités dans le rapport étudiant de cartographie AUAH (ESB, WSO2, Keycloak, Zabbix, Pentaho, Odoo) ne sont pas tous déployés en production. | Contradiction avec le score Technologie BROME (43/100), l'absence de salle machine normée et l'absence d'API ROKHAS. | À valider par audit terrain |
| **H-03** | L'enveloppe d'investissement SI de l'AUAH sur 3–5 ans s'appuiera sur un cofinancement MATNUHPV / mutualisation réseau. | Taux de couverture propre calculé à 2,49 % sur 2019–2021 (3 % publié BROME p. 25 ; CA propre de 1,01 MDH/an). | À valider (Tutelle) |
| **H-04** | La DGCT (ROKHAS) et l'ANCFCC (Cadastre) acceptent la mise en place de conventions d'échange API / flux normalisés à moyen terme. | Prérequis indispensable à l'élimination des ressaisies et à la fiabilité du référentiel foncier. | À valider (Interministériel) |

### 4.2 Contraintes
- **Réglementaires** : Loi 09-08 (CNDP), Loi 05-20 (DGSSI — souveraineté des données au Maroc), Loi 43-20 (signature électronique), Loi 55-19 (simplification), Loi 66-12 (réallocation du contrôle de chantier), Code des marchés publics.
- **Organisationnelles** : Organigramme AUAH figé (Décret 2-03-221) sans Division DSI (simple Service Informatique rattaché au Directeur) ; effectif IT très réduit.
- **Budgétaires** : Couverture propre limitée à 2,49 % (financement majoritaire par dotations publiques et autres ressources budgétaires) ; forte rigidité des charges RH (~75% du fonctionnement au niveau réseau).
- **Continuité de service** : Maintien impératif des délais réglementaires (2 jours ouvrables / 48 h ouvrées pour les notes de renseignements, Décret 2-18-577 ; commissions d'instruction) pendant toute la transition (exclusion du *Big Bang*).

---

## 5. Parties prenantes et cartographie Intérêt / Influence

### 5.1 Inventaire des parties prenantes
| Catégorie | Partie prenante | Rôle / Attentes clés | Intérêt | Influence | Stratégie de gestion |
|---|---|---|---|---|---|
| **Tutelle & Direction** | MATNUHPV (Direction de l'Urbanisme / SG) | Financement, mutualisation réseau, cohérence avec `taamir.gov.ma` et veille urbaine | Fort | Forte | **Gérer étroitement** (Sponsor réseau) |
| **Tutelle & Direction** | Directeur de l'AUAH & Chargé de Mission | Sponsor local, arbitrages métiers, image institutionnelle, pilotage par indicateurs | Fort | Forte | **Gérer étroitement** (Sponsor local) |
| **IT** | Service de l'Informatique (AUAH) | Exploitation BDU/SIG, maintenance parc, portage technique de la cible | Fort | Moyenne | **Gérer étroitement** (Équipe cœur) |
| **Métiers cœur** | Département Gestion Urbaine & Réglementation (Instruction, Contrôle, Juridique) | Réduction des délais, fin de double saisie ROKHAS, sécurité juridique des avis | Fort | Forte | **Gérer étroitement** (Data/Process Owners) |
| **Métiers cœur** | Département Études & Topographie (Études, Urbanisme, Foncier, Topo) | Fiabilité SIG/BDU, couches vecteurs, historique parcellaire, délivrance NR < 24h (plafond RGC 2 j. ouvrables) | Fort | Forte | **Gérer étroitement** (Data/Process Owners) |
| **Support** | Division Affaires Administratives & Financières (Personnel/Doc, Budget/Marchés) | Exécution budgétaire, marchés IT, formation digitale, archivage/GEC | Moyen | Moyenne | **Maintenir informé / Associer** |
| **Partenaires clés** | Communes, Wilaya/Province, CRI, DGCT (`ROKHAS`) | Fluidité des commissions, interopérabilité ROKHAS, délais d'autorisation | Moyen | Forte | **Maintenir satisfait** (Conventions API) |
| **Partenaires données** | ANCFCC (Conservation Foncière / Cadastre), ABH, ONEE | Échange de couches cadastrales, statuts fonciers, servitudes | Faible à Moyen | Forte | **Maintenir satisfait** (Protocoles d'échange) |
| **Régulateurs** | CNDP (Loi 09-08), DGSSI (Loi 05-20) | Conformité données personnelles, souveraineté et cybersécurité | Faible | Forte | **Maintenir satisfait** (Conformité stricte) |
| **Prestataires** | Bureaux d'Études (BET), Éditeurs/Intégrateurs IT | Standards livrables SIG/DAO, contrats de maintenance, SLA | Moyen | Moyenne | **Maintenir informé** (Cahiers des charges) |
| **Usagers** | Citoyens, Architectes, Promoteurs, Notaires, Investisseurs | Transparence, e-services 100% en ligne, paiement sécurisé, délais courts | Fort | Faible | **Maintenir informé / Consulter UX** |

### 5.2 Matrice Intérêt × Influence (Synthèse visuelle)
```
Influence
  ▲
  │  [MAINTENIR SATISFAIT]                 [GÉRER ÉTROITEMENT]
  │  • DGCT (ROKHAS) / ANCFCC              • MATNUHPV (Tutelle)
  │  • CNDP / DGSSI                        • Directeur AUAH (Sponsor)
  │  • Communes / Wilaya / CRI             • Dépt. Gestion Urbaine (DGUR)
  │                                        • Dépt. Études & Topo (DET)
  ├───────────────────────────────────────────────────────────────────
  │  [SURVEILLER]                          [MAINTENIR INFORMÉ / ASSOCIER]
  │  • Autres administrations locales      • Service Informatique AUAH
  │                                        • Division AAF (Budget/RH)
  │                                        • Usagers (Citoyens, Architectes)
  │                                        • BET & Prestataires IT
  └───────────────────────────────────────────────────────────────────► Intérêt
```

---

## 6. Gouvernance du projet d'urbanisation et calendrier

### 6.1 Instances et rôles projet
- **Sponsor** : Directeur de l'AUAH (avec lien de coordination vers la Direction de l'Urbanisme / MATNUHPV).
- **Comité de Pilotage (COPIL)** : Directeur AUAH, Chefs de Départements (DET, DGUR), Chef DAAF, Chef du Service Informatique, représentant MATNUHPV. *Fréquence* : à chaque jalon de fin de phase. *Mission* : valider le cadrage, arbitrer les scénarios cibles, approuver le SDSI et les budgets.
- **Équipe d'Urbanisation (Architecture & Conseil)** : Architectes d'entreprise / Urbanistes SI (équipe projet), Chef du Service Informatique et référents métiers (1 par division). *Fréquence* : hebdomadaire. *Mission* : produire l'état des lieux, les modèles MEGA HOPEX, le diagnostic, les scénarios et la feuille de route.

### 6.2 Matrice RACI du projet d'urbanisation
*(R = Réalise ; A = Approuve — **un seul A par ligne** ; C = Consulté ; I = Informé)*

| Activité projet | Sponsor (Directeur) | COPIL | Équipe Urbanisation | Service IT | Métiers (DET/DGUR/DAAF) |
|---|---|---|---|---|---|
| Valider la fiche de cadrage (L1) | **A** | C | **R** | C | C |
| Réaliser l'état des lieux As-Is & modèles HOPEX (L2/L5) | I | **A** | **R** | **R** | C |
| Valider le diagnostic et la matrice TIME (L2) | I | **A** | **R** | C | C |
| Concevoir la cible To-Be et comparer les scénarios (L3) | I | **A** | **R** | C | C |
| Approuver le Schéma Directeur SI et le budget (L4) | **A** | C | **R** | C | I |
| Valider le dispositif de gouvernance et la RACI cible (L4) | **A** | C | **R** | C | C |

*Justification du rôle `A` sur la ligne 2* : le **COPIL** (réunissant DET, DGUR, DAAF et Service IT) détient l'autorité collégiale d'approbation de la photographie factuelle As-Is (L2/L5) co-réalisée (`R`) par l'Équipe d'Urbanisation et le Service Informatique avant l'engagement du diagnostic. Chaque ligne respecte strictement la règle d'unicité (`1 seul A par ligne`).

### 6.3 Calendrier prévisionnel (Démarche en 5 phases — 12 semaines)
| Phase | Volets / Livrables | Semaines | Jalon clé |
|---|---|---|---|
| **Phase 0 — Cadrer** | Volet A (`L1`) | S1 – S2 | Validation Fiche de cadrage par le Sponsor |
| **Phase 1 — Comprendre (As-Is)** | Volets B & C (`L2` + modèles HOPEX As-Is) | S3 – S5 | Validation Diagnostic & Matrice TIME en COPIL |
| **Phase 2 — Concevoir (To-Be)** | Volet D (`L3` + POS & cible HOPEX) | S6 – S8 | Arbitrage du scénario cible en COPIL |
| **Phase 3 — Planifier (SDSI)** | Volet E (`L4` partie 1 + Roadmap HOPEX) | S9 – S10 | Validation Trajectoire, Lots & Budget |
| **Phase 4 — Gouverner & Restituer** | Volet F (`L4` partie 2, `L5`, `L6`) | S11 – S12 | Approbation finale du SDSI & Soutenance |

---

## 7. Registre des risques du projet et parades (8 risques)

| ID | Risque projet | Prob. | Impact | Criticité | Parade / Mesure de mitigation | Responsable |
|---|---|---|---|---|---|---|
| **R1** | **Données As-Is incomplètes ou déclaratives** (écart entre le rapport BROME déclaratif, la cartographie étudiante et la réalité terrain AUAH). | Forte | Fort | **Critique** | Croiser systématiquement ≥ 2 sources ; isoler toute donnée non vérifiée dans un tableau d'hypothèses à valider avant lancement des lots. | Équipe Urbanisation |
| **R2** | **Faible adhésion des métiers et résistance culturelle** (score culture digitale AUAH à 29/100, dernier rang national). | Forte | Fort | **Critique** | Associer les chefs de division (DET, DGUR, DAAF) dès le cadrage ; planifier des *quick wins* visibles (fin des doubles saisies) et un plan d'acculturation. | Sponsor / Métiers |
| **R3** | **Surcharge et sous-effectif du Service Informatique** (simple service rattaché au Directeur, absence de DSI structurée). | Forte | Fort | **Critique** | Privilégier la mutualisation réseau (socle commun MATNUHPV) et l'externalisation encadrée (AMOA / TMA sous SLA) plutôt que le développement interne lourd. | Sponsor / Service IT |
| **R4** | **Blocage d'interopérabilité avec les partenaires externes** (DGCT/ROKHAS, ANCFCC/Cadastre). | Moyenne | Fort | **Élevée** | Porter les conventions API au niveau ministériel (MATNUHPV) ; prévoir un palier transitoire (connecteurs/imports structurés) sans bloquer la Vague 1. | MATNUHPV / COPIL |
| **R5** | **Contrainte budgétaire forte à l'AUAH** (taux de couverture propre calculé à 2,49 %, 3 % publié BROME). | Forte | Fort | **Critique** | Structurer la trajectoire par vagues plafonnées, démontrer le coût de l'inaction et maximiser les briques mutualisées financées au niveau du réseau. | Sponsor / DAAF |
| **R6** | **Rejet ou obsolescence de la cartographie MEGA HOPEX** (effet « document mort » après la mission). | Moyenne | Moyen | **Moyenne** | Adopter un méta-modèle pragmatique (5 concepts clés), nommer un garant du référentiel et lier la mise à jour au « permis de construire » des projets. | Service IT / Urbaniste |
| **R7** | **Non-conformité réglementaire découverte tardivement** (Loi 09-08 CNDP, Loi 05-20 DGSSI, Loi 66-12). | Moyenne | Fort | **Élevée** | Intégrer les exigences CNDP/DGSSI dès la Phase 2 (*Security & Privacy by Design*) et prévoir un lot dédié de mise en conformité en Vague 1. | RSSI / Juridique |
| **R8** | **Dérive de périmètre (« vouloir tout urbaniser d'un coup »)** et effet tunnel. | Moyenne | Moyen | **Moyenne** | Verrouiller le périmètre à 2 niveaux (Socle commun + AUAH), appliquer une approche itérative en 3–4 vagues avec états intermédiaires viables. | COPIL / Urbaniste |
