# Guide Officiel de Soutenance Orale (20 minutes + 10 minutes Q&R)

**Module** : Gouvernance et Urbanisation des Systèmes d'Information (GUSI) — ENSA Al Hoceima, Filière TDIA3  
**Jury** : Pr. Redouan ABAKOUY  
**Supports officiels (durée réglementaire 20 min + 10 min Q&R, Cahier des charges p. 5)** :
- `livrables/L6_Soutenance_GUSI_AUAH.pdf` (Beamer 14 diapositives, 20 min + annexe Q&R)
- `livrables/L6_Soutenance_GUSI_AUAH_20min.pptx` (Version PowerPoint officielle 20 min, synchronisée)
- *Variante alternative compacte (non officielle)* : `Presentation_GUSI_AUAH_15min.pptx` (conservée comme format court 15 min)

---

## 1. Fil narratif et découpage chronométré (20 minutes exactes)

**Arc narratif** : *Pourquoi urbaniser ? → Où en sommes-nous ? → Quels problèmes prioritaires ? → Quelle cible ? → Comment y parvenir ? → Comment gouverner et mesurer les résultats ?*

| Segment | Durée | Cumul | Orateur | Périmètre & Livrables couverts | Slides (Beamer / PPTX 20 min) |
|---|---|---|---|---|---|
| **1. Cadrage & État des lieux As-Is** | **5 min 30** | 00:00 → 05:30 | **Yassir HAMRI** | Chapitres 1–2 (L1 / L2-B) : Contexte 29 AU + AUAH (BROME 2024, Décret 2-03-221), Objectifs SMART, 5 vues As-Is (dont Vue Fonctionnelle), 14 apps (1 460 kMAD), **BPMN P01 As-Is (multi-pools ROKHAS)**, hypothèses `H-01..H-09`. | S1–S4 (Beamer) / S1–S7 (PPTX) |
| **2. Diagnostic & Rationalisation** | **4 min 30** | 05:30 → 10:00 | **Amine ESSAOUIQUI** | Chapitre 3 (L2-C) : 6 défis SI, complexité $n(n-1)/2 = 91 \to 14$ (-84,6 %), Henderson & Venkatraman, dette technique 85 % RUN, **Matrice TIME** (64,7 % Migrer/Éliminer), pont d'échelles BROME 0–100 vs 5D 1–5. | S5 (Beamer) / S8–S12 (PPTX) |
| **3. Architecture Cible & Scénarios** | **4 min 30** | 10:00 → 14:30 | **Jalal GRINI** | Chapitre 4 (L3) : 10 principes TOGAF, règles I/L/P, **POS 6 zones / 14 îlots (6 niveaux)**, **BPMN P02 To-Be (< 24h)**, 6 briques + Cloud DGSSI & PRA, prérequis externes, **arbitrage pondéré S1/S2/S3 (4,24 / 4,16 à Coût 35 %)**. | S6–S7 (Beamer) / S13–S17 (PPTX) |
| **4. SDSI, Finances, Gouvernance & Démo** | **5 min 30** | 14:30 → 20:00 | **Amal DADDA AMAMI** | Chapitres 5–6 (L4 / L5) : Stratégie 6R, Strangler Pattern, 12 lots / 4 vagues (`3 790 kMAD`), **Modèle Excel 351 formules** (Inaction `6 607,4 kMAD`, Payback `4,40 ans` consolidé / `5,19 ans` cash strict, ROI `+21,9 %`, VAN `+422,0 kMAD`, sensibilité 3 cas), modèle Hybride réseau, 4 instances ISO 38500, RACI (1 A/ligne), Permis de construire 3 jalons, **Démo live Atelier Web + Kit L5**. | S8–S13 (Beamer) / S18–S23 (PPTX) |
| **5. Questions & Réponses Jury** | **10 min 00** | 20:00 → 30:00 | **Toute l'équipe** | Réponses chirurgicales appuyées sur le rapport, le classeur Excel, `traceability.json` et l'annexe Q&R. | S14 (Beamer) / Annexes PPTX |

---

## 2. Préparation renforcée — Yassir HAMRI (Chapitres 1–2, L1, L2-B, BPMN P01 As-Is)

### Notes orateur détaillées (00:00 → 05:30)

1. **Ouverture & Pourquoi urbaniser ? (00:00–01:30)** :
   - Poser l'approche à **deux niveaux** prescrite : le **socle commun des 29 Agences Urbaines** sous tutelle MATNUHPV (hors Casablanca) et l'étude de cas approfondie de l'**Agence Urbaine d'Al Hoceima (AUAH)**, en prolongation directe de la cartographie de l'an dernier.
   - Citer les faits vérifiés de **BROME v6.1 (avril 2024)** : `70 %` des AU développent en silo sans SDSI, `31 %` seulement (9/29) ont un contrat de maintenance, `100 %` hébergent sur serveurs locaux hors salle normée, `27 %` ont une sécurité complète.
   - Mettre en relief le **paradoxe de l'AUAH** : 50 agents (Décret n° 2-03-221, pas de Division DSI), budget moyen `40,44 MDH` (2019–2021) pour seulement `1,01 MDH` de recettes propres — taux de couverture exact de **`2,49 %`** (arrondi à `3 %` par BROME, dernier rang national) — et un paradoxe humain saisissant : **Leadership 74/100** mais **Culture Digitale 29/100 (29e/29)**, en zone **sismique (CAUA)**.
   - Présenter les **5 objectifs SMART (`OBJ-1` à `OBJ-5`)** unifiés : zéro ressaisie ROKHAS (V2), 100 % PA vecteur BDU (V2), Note de Renseignement `< 24h` pour un plafond légal de 48h (V3), conformité 09-08 / 05-20 + PRA ≤ 4h (V2), permis de construire SI et Culture ≥ 65/100 (V4).
   - Mentionner la gouvernance projet L1 : 12 semaines, 8 risques, et **RACI projet strictement conforme à 1 seul A par ligne** (COPIL = `A` sur la validation contradictoire de l'état des lieux As-Is).

2. **État des lieux As-Is en 5 vues obligatoires (01:30–03:30)** :
   - Préciser d'emblée : nous conservons la **Vue Organisationnelle** (Décret 2-03-221 : DET, DGUR, DAAF, Service IT) comme cadrage institutionnel, et nous couvrons explicitement les **5 vues obligatoires du cours** : **Métier**, **Fonctionnelle** (zones/blocs existants et carences), **Applicative** (14 applications, estimation analytique `1 460 kMAD/an` dont `33,9 %` absorbés par des silos support), **Données** (BDU + 5 MCD officiels sans clé parcellaire unifiée) et **Technique** (46 PC fixes, **7 portables = 14 % mobilité**, serveurs locaux sans PRA).
   - Insister sur la **rigueur épistémologique** : nous avons refusé de recopier comme As-Is les briques WSO2, Keycloak, Odoo ou Veeam mentionnées dans le rapport étudiant de l'an dernier (p. 78–82), car elles contredisent le score Technologie BROME de 43/100. Elles sont isolées en **hypothèse `H-02`** à vérifier par audit terrain et positionnées proprement en **architecture cible To-Be**.
   - Préciser la transparence sur les 12 flux (`F01`–`F12`) : **10/12 (83,3 %)** sont manuels (6) ou par fichiers plats (4) ; **11/12 (91,7 %)** ne sont pas entièrement automatisés ; un seul (`F05`) est automatisé. Les modes de `F04` (`FICHIER`) et `F06` (`SEMI-AUTO`), absents des PDF sources, sont explicitement déclarés en hypothèse `H-09`.

3. **Focus BPMN 2.0 P01 As-Is — La rupture ROKHAS (03:30–05:30)** :
   - Expliquer le diagramme `P01_Instruction_Autorisations_AsIs.bpmn` en insistant sur la **sémantique BPMN 2.0** : l'acteur externe (*Demandeur / Architecte & Plateforme ROKHAS DGCT*) est modélisé dans un **Pool externe séparé** relié au Pool interne AUAH par deux **Message Flows** (dépôt entrant et notification sortante).
   - Dérouler la rupture pas à pas : réception notification ROKHAS → **tâche manuelle d'impression et paraphe papier** au Bureau de Suivi → **ressaisie intégrale dans `APP-06`** → vérification PA/CAUA sur ArcGIS **sans lien automatique** → passerelle XOR : si *Favorable*, facturation manuelle (`F09`) ; si *Défavorable*, **non facturé** (manque à gagner de **`203,1 kMAD/an`** mesuré par BROME p. 25) → notification sur `rokhas.ma` dont les archives expirent après **6 mois**.
   - **Transition vers Amine** : *« Ce processus P01 matérialise la rupture opérationnelle : voyons maintenant comment le diagnostic formalise ces dysfonctionnements et comment l'architecture cible y répond. »*

---

## 3. Notes orateurs — Amine ESSAOUIQUI, Jalal GRINI & Amal DADDA AMAMI

### Amine ESSAOUIQUI — Chapitre 3 : Diagnostic & Rationalisation (05:30 → 10:00)
- **Spaghetti & 6 défis (2 min)** : 6 défis SI (dette technique 85 % RUN, cybersécurité 27 % réseau, conformité 09-08/05-20) ; démonstration mathématique $L_{\text{p2p}} = \frac{14 \times 13}{2} = 91$ liaisons ramenées à $14$ via Bus API (**-84,6 %**) ; double rupture d'**Henderson & Venkatraman** (Leadership 74 vs Culture 29, ISO 9000 vs Tech 43).
- **Matrice TIME & Maturité 5D (2 min 30)** : Seuils stricts `Valeur ≥ 4` et `Qualité ≥ 3` → **64,7 % du Run (945 kMAD/an)** absorbés par des applications à *Migrer* (6) ou *Éliminer* (3) ; pont explicite entre l'échelle BROME (`49/100`, moyenne exacte `49,29`) et les 5 dimensions GUSI (`4 axes ex æquo à 7,5`).
- **Transition vers Jalal** : *« Le diagnostic établit clairement ce qu'il faut migrer et éliminer : Jalal va maintenant présenter l'architecture cible 2030 et l'arbitrage pondéré des scénarios. »*

### Jalal GRINI — Chapitre 4 : Architecture Cible & Scénarios (10:00 → 14:30)
- **POS 6 zones & BPMN P02 To-Be (2 min 30)** : 10 principes TOGAF (Énoncé / Justification / Implications), règles Interdiction / Limitation / Prescription, **POS en 6 zones et 14 îlots** respectant la hiérarchie stricte à 6 niveaux (`1 propriétaire unique par îlot`), 6 briques structurantes, parcours cible **BPMN P02 Note de Renseignement `< 24h`** (plafond légal 48h, signature Loi 43-20), Cloud Souverain qualifié DGSSI + PRA distant (`RTO ≤ 4h`, `RPO ≤ 1h`), et prérequis externes (conventions DGCT/ANCFCC).
- **Arbitrage multicritères & sensibilité (2 min)** : **S2 Hybride Mutualisé = 4,24/5** (vs S1 2,45 et S3 2,80), confirmé robuste lorsque le poids du critère Coût passe de 20 % à 35 % (**4,16/5** vs 2,68 et 2,55).
- **Transition vers Amal** : *« Le scénario hybride S2 étant démontré robuste, Amal va en présenter le Schéma Directeur 2027–2030, le modèle financier reproductible, la gouvernance et la démonstration de nos livrables. »*

### Amal DADDA AMAMI — Chapitres 5–6 : SDSI, Finances, Gouvernance & Démo (14:30 → 20:00)
- **SDSI & Modèle Financier Excel 351 formules (2 min 30)** : Stratégie **6R**, **Strangler Pattern** (zéro Big Bang), **12 lots en 4 vagues** (`V1 720`, `V2 1 670`, `V3 980`, `V4 420` = **`3 790 kMAD`**, `+10 %` réserve = `4 169 kMAD`), critères d'acceptation mesurables ; Inaction `+5 %/an` = **`6 607,4 kMAD`** sur 4 ans → économie OPEX **`+2 127,4 kMAD`** (`-42 %` en 2030). **Séparation anti-double comptage** : Cas Central consolidé (OPEX + recettes BROME `203,1 kMAD/an` + `2,5 ETP = 350 kMAD/an`) → **ROI 5 ans `+21,9 %`**, **VAN(6 %) `+422,0 kMAD`**, **Payback `4,40 ans`** ; Vue Budgétaire Stricte (cash pur, hors ETP) → **Payback `5,19 ans`**, **VAN 6 ans `+385,7 kMAD`** ; sensibilité 3 cas (*Prudent* `5,87 ans` / *Optimiste* `4,07 ans`) ; modèle Hybride réseau MATNUHPV.
- **Gouvernance ISO 38500 & Démo live (3 min)** : 4 instances proportionnées, rôles existants (Décret 2-03-221) vs proposés/mutualisés, **RACI 6 décisions (strictement 1 A/ligne)**, **Permis de construire 3 jalons**, dérogations ≤ 12 mois, Data Owner/Steward/Custodian, acculturation (`29 → ≥ 65/100`), **démo live Atelier Web + Kit MEGA HOPEX L5 + `16/16 PASS` QA**, et conclusion sur les KPIs 2030.

---

## 4. Script de démonstration en direct (2 minutes) et Plan de secours hors ligne

### Script de démonstration live (2 min chrono)
1. **Lancement local** (pré-ouvert avant l'entrée du jury) : `python -m http.server 8080` → `http://localhost:8080/web/`.
2. **00:00–00:30 — Onglet *POS cible et flux*** : cliquer la bascule **Existant As-Is** → **Cible To-Be (Bus API)** pour illustrer visuellement la chute de 91 à 14 liaisons, puis cliquer sur *Zone Référentiel*.
3. **00:30–01:00 — Onglet *Scénarios et TCO*** : glisser le curseur *Poids Coût* de `20 %` à `35 %` puis `50 %` devant le jury pour démontrer en direct que **S2 reste n°1** (`4,24` → `4,16`) et montrer le tableau des 4 cas financiers issus d'Excel.
4. **01:00–01:30 — Onglet *Traçabilité et hypothèses*** : filtrer sur `OBJ-1` pour tracer `ROKHAS (BROME p. 29–30) → L05/L09 → KPI-01 → Critère d'acceptation`.
5. **01:30–02:00 — Onglet *Modèles BPMN et ArchiMate*** : afficher `P01 Instruction As-Is` (2 Pools + MessageFlows) et basculer sur `P02 Note de Renseignement To-Be (< 24h)`, puis ouvrir brièvement `livrables/Modele_Financier_SDSI_AUAH.xlsx` (onglet `Controles_Coherence` → `TOUS CONTROLES OK`).

### Plan de secours hors ligne (zéro dépendance réseau)
- **Zéro Wi-Fi nécessaire** : `web/index.html` s'ouvre directement en double-clic (`file:///...`) grâce aux données embarquées dans `web/data.js` et `web/models.js`, et le visualiseur BPMN bascule automatiquement sur le **rendu vectoriel SVG multi-pools local** sans appel CDN.
- **Panne PC / projecteur** : disposer en local et sur clé USB du PDF consolidé `rapport/Rapport_GUSI_Urbanisation_SI_AUAH.pdf`, du Beamer `livrables/L6_Soutenance_GUSI_AUAH.pdf` et du classeur `livrables/Modele_Financier_SDSI_AUAH.xlsx`.

---

## 5. Banque de 20 questions difficiles du jury et réponses préparées

1. **Où est la preuve primaire du chiffre de `1 460 kMAD/an` de coût Run As-Is ?**  
   *Réponse* : Il n'existe pas de grand livre IT public de l'AUAH (documenté dans `docs/SOURCES_MANQUANTES.md`, réf. `SM-01`). Ce chiffre est donc explicitement classé en **Estimation financière (`H-05`)**, construite analytiquement par famille applicative (7,1 % du budget de fonctionnement vérifié de `20 664,73 kDH`, BROME p. 22) et vérifiable dans l'onglet `Baseline_AsIs` du classeur Excel.
2. **Pourquoi avoir recalculé la VAN à `+422,0 kMAD` et le Payback à `4,40 ans` (et `5,19 ans` en cash strict) ?**  
   *Réponse* : Notre audit qualité a détecté que la première version utilisait un arrondi imprécis en 2031 (`790` au lieu de `1 863,37 - 1 030 = 833,37 kMAD`). Nous avons reconstruit tout le modèle sur 6 ans dans Excel avec **351 formules vives** (`=NPV`, interpolation exacte) et séparé strictement les flux budgétaires directs de la valorisation de productivité (2,5 ETP) pour éviter tout double comptage.
3. **Les `350 kMAD/an` de productivité (2,5 ETP) sont-ils vraiment de l'argent économisé dans un établissement public ?**  
   *Réponse* : Non, ce sont des gains d'opportunité (réallocation de temps agent vers l'instruction et le contrôle Loi 66-12), pas une réduction de masse salariale. C'est précisément pour cela que notre modèle Excel et notre Chapitre 5 affichent une **Vue Budgétaire Stricte hors ETP** : même sans compter un seul dirham de productivité ETP, le projet est rentable en **5,19 ans** (`VAN 6 ans = +385,7 kMAD`, `ROI 6 ans = +24,0 %`).
4. **Comment l'AUAH peut-elle financer `3 790 kMAD` avec un autofinancement de `2,49 %` ?**  
   *Réponse* : Elle ne le finance pas seule. Le scénario S2 repose sur un **socle mutualisé financé à l'échelle du réseau MATNUHPV (29 AU)**, un lissage sur 4 vagues annuelles, un cofinancement ministériel (`H-03`), des économies OPEX cumulées de `+2 127,4 kMAD` et l'activation du levier tarifaire BROME sur les avis défavorables (`+203,1 kMAD/an`, p. 25).
5. **Que se passe-t-il si la DGCT refuse ou retarde l'ouverture d'une API `rokhas.ma` en 2028 ?**  
   *Réponse* : C'est le risque `RS2` (identifié dès le cadrage). Deux parades : portage institutionnel par le MATNUHPV au COSI réseau (convention DGCT/MATNUHPV), et **palier transitoire** dans le lot `L05` via un connecteur d'import/export structuré supervisé, encadré par une dérogation d'architecture tracée ≤ 12 mois, sans bloquer les lots `L01` à `L04` ni `L06`–`L08`.
6. **Votre architecture cible (WSO2, Keycloak, Cloud DGSSI, ERP, DWH) est-elle réaliste pour une agence de 50 agents sans Division DSI ?**  
   *Réponse* : Elle serait **irréaliste en mode local autonome (Scénario S3, rejeté à 2,80/5)**. Elle devient parfaitement réaliste en **Scénario S2 Hybride Mutualisé**, car l'exploitation lourde (Cloud DGSSI, passerelle API, IAM, SOC, ERP) est **opérée centralement au niveau du réseau MATNUHPV / prestataire TMA sous SLA**, tandis que le Service IT local se concentre sur le support de proximité, le paramétrage CAUA et le pilotage des contrats.
7. **Prouvez-moi que vos modèles ont réellement été importés dans MEGA HOPEX.**  
   *Réponse* : Nous ne prétendons pas les avoir importés localement car le logiciel propriétaire MEGA HOPEX n'est pas installé sur nos postes. Conformément à la déontologie académique, `docs/VALIDATION_HOPEX.md` et `docs/SOURCES_MANQUANTES.md` (`SM-07`) le signalent explicitement comme **action manuelle restante**, tout en prouvant la validité XML/sémantique de nos fichiers BPMN 2.0 (multi-pools), ArchiMate 3.1 (47 éléments, 2 vues) et 6 CSV par notre script `validate_project.py`.
8. **Pourquoi avoir rejeté les technologies (Keycloak, Odoo, Veeam, ENVI) du rapport de cartographie de l'an dernier ?**  
   *Réponse* : Par croisement contradictoire des sources : BROME 2024 (source officielle MATNUHPV) attribue à l'AUAH un score Technologie de 43/100 et confirme l'absence de salle serveur normée. Confondre des briques projetées avec l'existant fausserait tout le diagnostic. Nous les avons donc isolées en **hypothèse `H-02`** à vérifier sur site et reclassées proprement en **architecture cible To-Be**.
9. **Pourquoi S2 bat-il S1 même lorsque le poids du coût passe à 35 % ?**  
   *Réponse* : Parce que S1 (*Fil de l'eau*, 950 kMAD CAPEX) subit la dérive complète d'inaction (`6 607,4 kMAD` OPEX sur 4 ans, soit `7 557,4 kMAD` de TCO) tout en obtenant `1,5/5` en Alignement, Valeur et Risques. S2 conserve `3,8/5` en Maîtrise des coûts grâce à la mutualisation et domine tous les autres critères (`4,16/5` vs `2,68/5`).
10. **Quelle différence faites-vous entre `83,3 %` et `91,7 %` sur vos 12 flux ?**  
    *Réponse* : Sur 12 flux, 6 sont manuels et 4 sont fichiers plats, soit **10/12 = 83,3 %** de flux manuels/fichiers ; en ajoutant 1 flux semi-automatique (`F06`), **11/12 = 91,7 %** ne sont pas entièrement automatisés ; seul `F05` (`8,3 %`) est automatisé.
11. **Comment justifiez-vous la classification de `F04` (`FICHIER`) et `F06` (`SEMI-AUTO`) ?**  
    *Réponse* : Aucun des deux PDF sources ne spécifie ce mode technique. Nous avons donc retenu l'hypothèse la plus logique fonctionnellement (batch SIG pour `F04`, formulaire web repris manuellement pour `F06`), aligné 100 % des livrables dessus, et déclaré explicitement **`H-09`** à confirmer lors de l'audit IT.
12. **Pourquoi avoir mis `COPIL = A` sur la ligne As-Is de la RACI projet ?**  
    *Réponse* : Parce qu'une photographie As-Is couvre simultanément DET, DGUR, DAAF et Service IT. L'équipe d'urbanisation et le Service IT co-réalisent (`R`), mais seul le **COPIL** détient la légitimité inter-départements pour approuver (`A`) contradictoirement l'état des lieux avant le diagnostic.
13. **Qui est propriétaire (`Data Owner`) de la BDU et qui la sécurise ?**  
    *Réponse* : Triptyque DAMA-DMBOK : le **Data Owner** est le chef du **DET (Division Études Foncières & Topographie)** ; le **Data Steward** est un ingénieur topographe référent ; le **Data Custodian** est le Service Informatique / opérateur Cloud souverain.
14. **Comment passez-vous de l'échelle BROME `0–100` (`49/100`) à l'échelle GUSI `1–5` ?**  
    *Réponse* : Les deux échelles mesurent des objets distincts : BROME (0–100, moyenne exacte `49,29`) agrège 7 axes managériaux déclaratifs ; notre grille 5D (1–5) évalue la maturité d'urbanisation pondérée par criticité. Un score BROME Technologie de 43/100 correspond à `1,5/5` en Architecture/Sécurité car l'absence d'API, de PRA et de salle normée bloque le niveau 2 (*standardisé*).
15. **Pourquoi la cible Note de Renseignement est-elle `< 24h` alors que la loi impose `48h` ?**  
    *Réponse* : `48h` est le **plafond légal impératif** ; viser une moyenne opérationnelle de **`< 24h`** grâce à l'intersection spatiale automatisée BDU + signature électronique Loi 43-20 ménage une marge de sécurité de 24h pour les dossiers complexes et garantit 100 % de respect du délai légal.
16. **Comment relever la Culture Digitale de `29/100` (dernier rang national) à `≥ 65/100` ?**  
    *Réponse* : Par 4 leviers concrets engagés dès la Vague 1 (`L03`, 240 kMAD) : équipements mobiles (+15 portables, mobilité `14 % → 44 %`), Quick Win immédiat (moulinette DWG), plan de formation par profil pour les 50 agents, et réseau d'ambassadeurs métiers (DET/DGUR/DAAF), avec jalons mesurés à `45/100` en V1 et `55/100` en V3.
17. **Comment empêcher que la cartographie MEGA HOPEX devienne obsolète en 6 mois ?**  
    *Réponse* : En couplant sa mise à jour au **Jalon 3 (Avant MEP)** du *Permis de construire SI* : aucune recette finale ni paiement fournisseur DAAF n'est libéré sans mise à jour des fiches et flux dans le référentiel, complété par une revue semestrielle.
18. **Quels sont vos 3 principaux garde-fous réglementaires marocains ?**  
    *Réponse* : **Loi 09-08 (CNDP)** dès V1 (`L01` : Correspondant DPO, registre traitements, AIPD) ; **Loi 05-20 (DGSSI)** dès V1–V2 (`L01`/`L04` : PSSI, Cloud souverain qualifié au Maroc, maCERT) ; **Loi 43-20** en V2 (`L07` : parapheur électronique probant pour les NR et avis).
19. **Comment mesurerez-vous réellement les bénéfices post-déploiement ?**  
    *Réponse* : Par une **revue des bénéfices post-MEP à `T + 6 mois`** pilotée par le COPROJ et rapportée au COSI sur les 10 KPIs (`KPI-01` à `KPI-10`) : logs API Gateway (`KPI-01`), horodatage portail E-Note (`KPI-02`), tests annuels de bascule PRA (`KPI-05`), suivi comptable DAAF (`KPI-07`) et ré-évaluation annuelle Culture Digitale (`KPI-08`).
20. **Qu'est-ce qui prouve la cohérence globale de tous vos livrables ?**  
    *Réponse* : Une source canonique unique (`data/auah_gusi_data.json`), un registre de traçabilité (`data/traceability.json`), un modèle Excel vérifié sans erreur (`351 formules`), et un script d'assurance qualité automatisé (`scripts/validate_project.py` + GitHub Actions) qui passe **16/16 contrôles** avec code retour `0`.
