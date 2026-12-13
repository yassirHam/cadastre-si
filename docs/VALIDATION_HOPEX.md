# Validation du Kit de Modélisation MEGA HOPEX (Livrable L5)

## 1. Statut transparent vis-à-vis de MEGA HOPEX

> **Transparence méthodologique (Bloquant externe identifié)** : le logiciel propriétaire **MEGA HOPEX** (licence commerciale / serveur académique) n'étant pas installé sur l'environnement de travail local, **aucun fichier natif `.mgr`/`.mgl`, aucune capture d'écran HOPEX et aucun journal d'import HOPEX n'ont été fabriqués**. Le projet fournit un **kit d'importation strictement conforme aux standards OMG BPMN 2.0, The Open Group ArchiMate 3.1 Open Exchange et CSV UTF-8 BOM**, intégralement vérifié par script XML/sémantique (`scripts/validate_project.py`). L'importation manuelle dans MEGA HOPEX et l'export PDF natif des diagrammes constituent une **action manuelle obligatoire de l'équipe avant dépôt final** (voir `docs/SOURCES_MANQUANTES.md`, réf. `SM-07`).

---

## 2. Inventaire du kit standardisé livré (`hopex/`)

| Artefact | Standard | Contenu vérifié | Cible MEGA HOPEX | Outil ouvert de prévisualisation |
|---|---|---|---|---|
| `hopex/bpmn/P01_Instruction_Autorisations_AsIs.bpmn` | OMG BPMN 2.0 XML + BPMN-DI | Collaboration **multi-pools** : Pool externe *Demandeur / ROKHAS* ↔ **2 Message Flows** ↔ Pool interne *AUAH* (2 couloirs : *Bureau de Suivi*, *Instruction & SIG*), Start/End Message Events, passerelle XOR. | **HOPEX BPA** (*Import BPMN 2.0*) | `web/index.html` (`bpmn-js`), Camunda Modeler, `demo.bpmn.io` |
| `hopex/bpmn/P02_Note_Renseignement_ToBe.bpmn` | OMG BPMN 2.0 XML + BPMN-DI | Collaboration **multi-pools** : Pool externe *Usager / Portail auah.ma* ↔ **2 Message Flows** ↔ Pool interne *AUAH* (2 couloirs : *Socle API/BDU/GED*, *Service Topographie*), cible `< 24h` (légal 48h). | **HOPEX BPA** (*Import BPMN 2.0*) | `web/index.html` (`bpmn-js`), Camunda Modeler, `demo.bpmn.io` |
| `hopex/archimate/AUAH_Urbanisation_SI_ArchiMate31.xml` | ArchiMate 3.1 Open Exchange XML | **47 éléments** (2 groupements As-Is/To-Be, 10 Capacités, 7 Processus, 14 Applications As-Is, 6 Briques To-Be, 5 Données, 3 Nœuds Tech), **44 relations** (`Flow`, `Serving`, `Realization`, `Access`), **2 vues graphiques** (*Vue 1 As-Is* et *Vue 2 To-Be 4 couches*). | **HOPEX EA / ITA** (*Import ArchiMate Open Exchange*) | **Archi** (*File → Import → Open Exchange File*), `web/index.html` |
| `hopex/csv/01_applications_portfolio_TIME_6R.csv` | CSV UTF-8 BOM (`;`) | 14 applications, dénominations HOPEX, statuts preuve, coûts, TIME, 6R, lots et POS. | **HOPEX ITBM / ITA** (*Import Wizard*) | Excel, LibreOffice Calc |
| `hopex/csv/02_flux_interfaces_AsIs_ToBe.csv` | CSV UTF-8 BOM (`;`) | 12 flux (`F01`–`F12`), `F04=FICHIER` et `F06=SEMI-AUTO` synchronisés (`H-09`), modes cibles API/OGC. | **HOPEX ITA** (*Import Wizard*) | Excel, LibreOffice Calc |
| `hopex/csv/03_capacites_metier_maturite.csv` | CSV UTF-8 BOM (`;`) | 10 capacités métier, écarts calculés (`Imp. - Mat.`) et priorités. | **HOPEX EA** (*Capability Map*) | Excel, LibreOffice Calc |
| `hopex/csv/04_lots_projets_roadmap_SDSI.csv` | CSV UTF-8 BOM (`;`) | 12 lots (`L01`–`L12`) complets avec objectifs SMART, composants, bénéfices, critères d'acceptation, risques et KPIs. | **HOPEX ITBM** (*Portfolio / Roadmap*) | Excel, LibreOffice Calc |
| `hopex/csv/05_indicateurs_gouvernance_KPI.csv` | CSV UTF-8 BOM (`;`) | 10 KPIs (`KPI-01`–`KPI-10`) rattachés aux objectifs `OBJ-1`–`OBJ-5`. | **HOPEX Governance** | Excel, LibreOffice Calc |
| `hopex/csv/06_matrice_tracabilite_bout_en_bout.csv` | CSV UTF-8 BOM (`;`) | 12 chaînes de traçabilité `Source → Lot → KPI → Acceptation`. | **HOPEX EA** (*Traceability Matrix*) | Excel, LibreOffice Calc |

---

## 3. Résultats de l'audit structurel et sémantique (corrigés)

1. **Correction BPMN 2.0 (Pools vs Lanes)** : Dans la version initiale, le demandeur / ROKHAS était modélisé comme un couloir interne au Pool AUAH. Les deux fichiers `P01` et `P02` ont été refactorés selon la norme OMG BPMN 2.0 en **collaborations bi-pools** séparant l'entité externe (boîte noire) du processus interne AUAH, reliés par des **`bpmn:messageFlow`** sur des événements de type `messageEventDefinition`.
2. **Séparation explicite As-Is / To-Be dans ArchiMate 3.1** : Ajout des éléments `Grouping` (`id-GRP-ASIS`, `id-GRP-TOBE`), préfixage explicite `[As-Is]` / `[To-Be]` et génération de **2 diagrammes distincts** (*Vue 1 As-Is* et *Vue 2 To-Be 4 couches*).
3. **Synchronisation terminologique et chiffrée** : `F04` (`FICHIER`, `H-09`), `F06` (`SEMI-AUTO`, `H-09`), scores de risque `APP-04/05/07/09` et cible NR (`< 24h cible / 48h légal`) sont désormais 100 % alignés entre `auah_gusi_data.json`, les CSV, ArchiMate, BPMN, le rapport et l'atelier web.
4. **Contrôle automatisé XML** : `scripts/validate_project.py` vérifie l'intégrité XML, l'unicité de tous les identifiants, la validité de chaque `sourceRef`/`targetRef`/`elementRef`, l'existence des coordonnées `BPMN-DI` pour chaque nœud/arête, et la correspondance exacte avec `data/auah_gusi_data.json`.

---

## 4. Procédure pas-à-pas d'importation dans MEGA HOPEX (action équipe)

1. **Créer le référentiel** : ouvrir **MEGA HOPEX**, créer un espace de travail `AUAH_GUSI_2027_2030` (profil *Enterprise Architecture + Business Process Analysis*).
2. **Importer les processus BPMN 2.0 (HOPEX BPA)** :
   - Menu *Import → BPMN 2.0 XML* → sélectionner `hopex/bpmn/P01_Instruction_Autorisations_AsIs.bpmn`.
   - Vérifier la création des 2 Pools (*Externe ROKHAS* et *AUAH*), des 2 couloirs internes et des 2 flux de messages pointillés. Exporter le diagramme en PDF natif (`HOPEX_P01_AsIs.pdf`).
   - Répéter avec `hopex/bpmn/P02_Note_Renseignement_ToBe.bpmn` → exporter `HOPEX_P02_ToBe.pdf`.
3. **Importer le modèle ArchiMate 3.1 (HOPEX EA / ITA)** :
   - Menu *Import → ArchiMate Open Exchange File* → sélectionner `hopex/archimate/AUAH_Urbanisation_SI_ArchiMate31.xml`.
   - Ouvrir les deux vues générées (*Vue 1 As-Is* et *Vue 2 To-Be 4 couches*), vérifier les relations `Flow`, `Serving`, `Realization`, `Access` et exporter en PDF natif (`HOPEX_ArchiMate_AsIs_ToBe.pdf`).
4. **Importer les tables en masse (HOPEX Import Wizard)** :
   - Menu *Tools → Import/Export → Excel/CSV Import* (séparateur `;`, encodage `UTF-8`), mapper les 6 fichiers `hopex/csv/01..06_*.csv` vers les objets *Application*, *Application Flow*, *Business Capability*, *Project/Lot*, *KPI*.
5. **Clôture de la preuve L5** : enregistrer le dossier d'export natif HOPEX (`.mgr` ou archive + PDF des diagrammes + captures d'écran) dans `hopex/exports_natifs/` et mettre à jour le statut de `SM-07`.
