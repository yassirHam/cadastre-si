# Socle factuel consolidé — Agences Urbaines & AUAH

Réconciliation factuelle entre :
1. `BROME_Rapport diagnostique - V6 - VF_251121_223712.pdf` (MATNUHPV / BROME, v6.1, 19/04/2024 — **source officielle de référence**)
2. `Organigramme de l'Agence Urbaine d'Al Hoceima.pdf` (Décret n° 2-03-221 du 04/05/2004, effectif 25/04/2005)
3. `Rapport Cartographie de SI AUAH.pdf` (projet étudiant ENSAH année précédente — **à croiser avec vigilance**)

> **Règle critique de fiabilité** : le rapport étudiant de l'an dernier (`Rapport Cartographie de SI AUAH.pdf`) mélange dans ses sections VI, VIII et IX l'existant réel de l'AUAH et des briques d'architecture avancées (ESB, WSO2, Keycloak, Zabbix, Veeam, Pentaho, Odoo, Payfit/Agirh) sans preuve indépendante de déploiement en production. L'absence de confirmation dans BROME ne prouvant pas leur absence effective, ces briques doivent être classées en Volet B comme **« présence et niveau de déploiement en production non confirmés — à vérifier par audit technique (`H-02`) »** et positionnées proprement en **briques cibles (Volet D)**.

---

## 1. Niveau 1 : Socle commun du réseau des Agences Urbaines (29 AU MATNUHPV)

### 1.1 Cadre juridique et institutionnel
- **Tutelle** : MATNUHPV (29 AU ; Casablanca est exclue car sous tutelle Ministère de l'Intérieur).
- **Textes clés** : Dahir portant loi n° 1-93-51 (10/09/1993), Loi 12-90 (urbanisme), Loi 25-90 (lotissements), Dahir 1-60-063 (PDAR), **Loi 66-12** + Arrêté 792-22 + Circulaire 7-22 (*retire le contrôle direct des chantiers aux AU*, limité au suivi des grands projets et notification des infractions), Décret 2-18-577 (RGC), Loi 55-19 (simplification), Loi 47-18 (CRI), Loi 09-08 (CNDP), Loi 05-20 (DGSSI), Loi 43-20 (signature/confiance électronique).
- **Processus communs** : **14 processus métiers normalisés** quasi-identiques dans les 29 AU (80% certifiées ISO 9000) ; seuls facturation et recouvrement divergent.

### 1.2 Constats transverses BROME (faits chiffrés 2022–2024)
- **Gouvernance & SDSI** : absence de stratégie digitale nationale et de SDSI commun ; chevauchement entre `taamir.gov.ma`, veille urbaine et système géo-décisionnel DAT.
- **SI métiers** : couverture moyenne déclarative **65%** ; **70%** des AU développent/acquièrent des modules en silo et **62%** ont des projets SI sur 2 ans (duplication massive sur 29 agences).
- **Maintenance** : seules **9/29 AU (31%)** ont un contrat de maintenance IT/portail.
- **Plateformes nationales** :
  - **ROKHAS (`rokhas.ma` / DGCT)** : 1 135 communes, >48 000 utilisateurs, utilisée par les 29 AU. **4 limites majeures** : (1) aucune API/interfaçage avec les SI internes des AU (ressaisie manuelle obligatoire), (2) accès aux archives limité à **6 mois**, (3) **pas d'historique parcellaire**, (4) statistiques insuffisantes et export incomplet.
  - **TAAMIR (`taamir.gov.ma` / DATU, 2021)** : Plans d'Aménagement en **format Raster uniquement** (pas de vecteur), **absence de couche cadastrale** (titres fonciers, domaine public/privé), absence de règlements de zones, d'équipements réalisés et de SDAU.
  - **CHIKAYA (`chikaya.ma`)** : réclamations encore retranscrites sur registre papier dans les AU.
- **Infrastructure & sécurité** :
  - **100% des AU** hébergent au moins un serveur en local **sans salle machine conforme aux standards**.
  - Seules **30%** utilisent partiellement le Cloud.
  - Seules **27%** disposent d'une sécurité complète (réseau + serveur + client) ; les autres n'ont que des antivirus postes clients.
  - **35%** des AU n'ont pas de messagerie professionnelle (recours à WhatsApp / messageries personnelles).
  - Seules **30%** ont une politique d'archivage documentée.
- **Finances réseau** : Subventions MATNUHPV > **968 MDH/an** ; charges RH jusqu'à **75%** du fonctionnement ; CA propre cumulé (29 AU) ~**137 MDH/an** ; gisement de **+57 MDH/an** via facturation des dossiers défavorables / paiement préalable.
- **Benchmark mutualisation** : **ROKHAS** et **MAJALISS** (DGCT) — modèle *« développer une fois, déployer partout »*.

---

## 2. Niveau 2 : Cas d'étude approfondi — Agence Urbaine d'Al Hoceima (AUAH)

### 2.1 Organisation (Décret n° 2-03-221 du 04/05/2004)
- Organigramme de **2ème génération (20 postes de management)** — figé depuis 2005 :
  - **Direction** : Directeur + Chargé de Mission + **Service de l'Informatique** (rattaché directement au Directeur, pas de Division IT/DSI dédiée).
  - **Division des Affaires Administratives et Financières (DAAF)** : (1) Service du Personnel, Formation & Documentation ; (2) Service du Budget, Marchés & Équipement.
  - **Département des Études et de la Topographie (DET)** :
    - *Division des Études* : Service des Études Générales ; Service de l'Urbanisme et de l'Architecture.
    - *Division des Études Foncières et de la Topographie* : Service des Études Foncières ; Service de la Topographie.
  - **Département de la Gestion Urbaine et de la Réglementation (DGUR)** :
    - *Division de la Gestion Urbaine* : Service de l'Instruction ; Service du Contrôle *(impacté par la Loi 66-12 : bascule vers suivi grands projets et constat/notification)*.
    - *Division des Affaires Juridiques et de la Réglementation* : Service des Affaires Juridiques ; Service de la Réglementation et de l'Orientation.
- **Spécificité territoriale** : Province d'Al Hoceima — zone à **risque sismique élevé** (Carte d'Aptitude à l'Urbanisation — CAUA), relief montagneux/littoral et forte proportion rurale.

### 2.2 Chiffres vérifiés AUAH (Source : BROME 2024)
| Indicateur | Valeur vérifiée AUAH | Positionnement réseau (29 AU) |
|---|---|---|
| Effectif total | **50 ressources** | Petite/moyenne agence |
| Budget total moyen (2019–2021) | **40 435 kMAD** (40,44 MDH) | Investissement : 19 770 kMAD ; Fonctionnement : 20 665 kMAD (413 kMAD/pers.) |
| Chiffre d'affaires moyen (2019–2021) | **1 008,05 kMAD** (1,35M en 2019 ; 0,82M en 2020 ; 0,86M en 2021) | 3ème plus faible hors AU sans revenus |
| CA / ressource | **20,16 kMAD/an** | Plus faible hors Laâyoune/Dakhla |
| Taux de couverture CA / Budget | **2,49 % calculé** (`1 008,05 / 40 435`) ; **3 % publié BROME p. 25** (écart non expliqué) | **Dernier rang national** (financement majoritaire par dotations publiques) |
| Couverture SI métier (déclaratif) | **90%** (9/10 modules ; manque **E-Instruction**) | Au-dessus de la moyenne (65%) |
| Services portail `auah.ma` | **8/11** (manque : Géoportail investissement, Prise de RDV, Suivi commissions) | Bon niveau déclaratif mais parcours non bout-en-bout |
| Parc matériel 2022 | **46 PC fixes, 7 PC portables (14%), 21 imprimantes, 6 scanners, 2 traceurs** | Très faible mobilité terrain |
| Patrimoine archives non numérisé | Déclare **Non** | À vérifier (politique d'archivage formelle non confirmée) |
| **Maturité digitale globale** | **49 / 100** | Parmi les **7 derniers** du Maroc |
| — Axe 1 : Leadership & Stratégie | **74 / 100** | Supérieur à la moyenne (64) — volonté directionnelle forte |
| — Axe 2 : Expérience client | **44 / 100** | Très inférieur à la moyenne (62) |
| — Axe 3 : Organisation & Culture digitale | **29 / 100** | **Dernier rang national (29/29)** vs moyenne 61 |
| — Axe 4 : Data Analytics | **72 / 100** | Supérieur à la moyenne (59) |
| — Axe 5 : Technologie | **43 / 100** | Inférieur à la moyenne (58) |
| — Axe 6 : Innovation | **30 / 100** | Très inférieur à la moyenne (52) |
| — Axe 7 : Communication digitale | **53 / 100** | Proche de la moyenne (50) |

### 2.3 Réconciliation avec le rapport Cartographie AUAH (l'an dernier)
- **Éléments confirmés et réutilisables** :
  - Structure organisationnelle et 19 processus métiers (avec 22 diagrammes BPMN existants à nettoyer/aligner sur les 14 processus normalisés BROME et la Loi 66-12).
  - **5 MCD officiels** de l'AUAH (Infractions, Dossiers, GED, Études, Études Foncières — avec géométries `Polygone`/`Point` en projection **Lambert Maroc**).
  - Outils SIG/DAO métier réels : **ArcGIS**, **AutoCAD**, **PostgreSQL/PostGIS** (BDU), portail **`auah.ma`**, **E-Note / Géoportail**, intégration avec **ROKHAS** et **Chikaya.ma**, **Bureau d'ordre électronique (GEC)**.
  - Douleurs confirmées : double saisie ROKHAS ↔ SI interne, pertes de précision DWG ↔ SHP, absence d'historique parcellaire, échanges lourds non structurés avec BET, absence de tableau de bord consolidé, hébergement 100% On-Premise rigide sans PRA distant.
- **Éléments du rapport de l'an dernier à traiter avec prudence (hypothèses / confusions As-Is vs To-Be)** :
  - **ESB, WSO2 (API Management), Keycloak (SSO), Zabbix, Veeam/Bacula, Pentaho ETL, Odoo, Payfit/Agirh, DroneDeploy, ENVI, Application mobile tablettes** : présentés au présent dans les schémas ArchiMate du rapport étudiant, mais **présence et niveau de déploiement en production non confirmés — à vérifier par audit technique (`H-02`)** (un score Technologie BROME de 43/100 ou l'absence de salle normée ne suffisant pas à prouver leur absence).
  - **Décision méthodologique** : dans notre **Volet B (As-Is)**, nous distinguons clairement les applications **avérées** (confirmées par BROME / `auah.ma` / MCD officiels) et les briques **hypothétiques / partielles** (déclarées dans le tableau des hypothèses à valider), tandis que les briques d'intégration moderne (API Gateway/ESB, IAM/SSO, PRA Cloud souverain, Data Warehouse/BI, GED normée) sont positionnées proprement dans l'**Architecture cible (Volet D)**.
