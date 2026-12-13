# Rapport Final de Préparation à la Soumission (`FINAL_READINESS_REPORT`)

**Projet** : Urbanisation du SI et Schéma Directeur des Agences Urbaines — Cas AUAH (Horizon 2027–2030)  
**Module** : Gouvernance et Urbanisation des Systèmes d'Information (GUSI) — ENSA Al Hoceima, Filière TDIA3  
**Encadrant** : Pr. Redouan ABAKOUY  
**Équipe** : Yassir HAMRI, Amine ESSAOUIQUI, Jalal GRINI, Amal DADDA AMAMI  

---

## 1. Évaluation exécutive

À l'issue de l'audit complet, des corrections méthodologiques, de la reconstruction du modèle financier en formules vives, de l'établissement de la traçabilité bout-en-bout, de la mise à niveau du kit MEGA HOPEX, de la validation automatisée et de la revue contradictoire de niveau jury, le dossier **Cadastre-SI** atteint un niveau de cohérence, de reproductibilité et de rigueur factuelle prêt pour soumission académique de très haut niveau.

**Un seul bloquant externe subsiste hors contrôle local** : l'importation manuelle du kit standardisé dans une instance réelle du logiciel propriétaire **MEGA HOPEX** et l'export PDF natif des diagrammes associés (`docs/VALIDATION_HOPEX.md`, réf. `SM-07`). Aucune preuve HOPEX n'a été fabriquée.

---

## 2. Évolution de la qualité : État initial vs État final

| Dimension | État initial (`f64b1b5`) | État final (post-remédiation) |
|---|---|---|
| **Cohérence RACI** | Ligne 2 RACI projet sans aucun `A` (bloquant P0) | **100 % conforme** : strictement `1 seul A par ligne` (projet et gouvernance), vérifié par QA auto |
| **Objectifs SMART** | Conflits `L1` vs Rapport (`< 48h` vs `< 24h`, V3 vs V4) | Registre unique (`OBJ-1..5`) synchronisé partout (`< 24h` cible / `48h` légal ; `OBJ-5` V4 avec jalons V1/V3) |
| **5 vues obligatoires (Volet B)** | `Vue Fonctionnelle` remplacée par `Vue Organisationnelle` | `Vue Organisationnelle` conservée en cadrage + **5 vues obligatoires** complètes dont `Vue Fonctionnelle As-Is` |
| **Flux `F04`/`F06` & Risques Apps** | `F04`/`F06` inversés ; 4 notes de risque divergentes | Unifiés (`F04=FICHIER`, `F06=SEMI-AUTO`, hyp. `H-09`) ; 14 apps 100 % alignées JSON/CSV/Rapport/Web |
| **Modèle financier** | Pas d'Excel ; erreurs 2031 (`790` vs `833,4`), VAN (`+285` vs `+422,0`), Payback (`4,3` vs `4,40`), ETP mêlé au cash | **`Modele_Financier_SDSI_AUAH.xlsx`** (10 onglets, **351 formules vives**, 0 erreur Excel COM) ; séparation cash strict (`5,19 ans`) vs consolidé (`4,40 ans`) ; 3 cas Prudent/Central/Optimiste |
| **Traçabilité & Sources** | Aucune matrice bout-en-bout ; pas de registre de pages vérifiées | `data/traceability.json` + `docs/MATRICE_TRACABILITE.md` (12 chaînes, 100 % budget/OBJ/KPI/Principes) + `docs/REGISTRE_SOURCES.md` (pages BROME/CARTO vérifiées) + `docs/SOURCES_MANQUANTES.md` |
| **Modélisation L5 (BPMN/ArchiMate)** | Acteur externe placé en couloir interne sur P01/P02 ; 1 vue ArchiMate | Collaborations BPMN 2.0 **bi-pools + MessageFlows** ; ArchiMate 3.1 **47 éléments / 44 relations / 2 vues As-Is & To-Be** ; 6 CSV ; `docs/VALIDATION_HOPEX.md` |
| **Rapport PDF** | 39 p. corps (sous 40–50 p.), police Palatino rejetée, 4 débordements mineurs | **52 p. totales = 42 p. corps hors annexes** (dans 40–50 p.), **Latin Modern**, `booktabs` pur, inspection visuelle PNG validée |
| **Soutenance (L6)** | PPTX calibré 15 min vs exigence officielle `20 min + 10 min Q&R` | Beamer 20 min + **PPTX 20 min synchronisé** + `docs/GUIDE_SOUTENANCE_20MIN.md` (plan 4 orateurs, notes Yassir renforcées, démo, secours hors ligne, 20 Q&R) |
| **Assurance Qualité (QA)** | Aucun contrôle automatisé | `scripts/validate_project.py` (**16/16 PASS**) + CI `.github/workflows/validate.yml` |

---

## 3. Matrice de conformité aux exigences du professeur (Pr. Redouan ABAKOUY)

| Volet / Exigence | Statut final | Preuve vérifiée |
|---|---|---|
| **Volet A (L1)** : Cadrage, 2 niveaux, exclusions, SMART, parties prenantes, RACI (1 A), risques, 12 sem. | **Conforme** | `livrables/L1-fiche-de-cadrage.md`, `rapport/chap01_cadrage.tex`, `QA-05`, `QA-10` |
| **Volet B (L2)** : 5 vues obligatoires (Métier, Fonctionnelle, Applicative, Données 5 MCD, Technique), 14 apps, 12 flux, 10 capacités, hypothèses | **Conforme** | `rapport/chap02_existant.tex`, `data/auah_gusi_data.json`, `QA-01..03` |
| **Volet C (L2)** : Henderson & Venkatraman, 6 défis, écarts capacités, maturité 5D, pont d'échelle BROME, TIME (`Val ≥ 4`, `Qual ≥ 3`), dette | **Conforme** | `rapport/chap03_diagnostic.tex`, `QA-02`, `QA-06`, `QA-07` |
| **Volet D (L3)** : 5 vues cibles, POS 6 zones, hiérarchie stricte 6 niveaux (14 îlots / 1 owner), 10 principes TOGAF, règles I/L/P, 3 scénarios + sensibilité, prérequis | **Conforme** | `rapport/chap04_architecture_cible.tex`, `Scenarios_S1_S2_S3`, `QA-08` |
| **Volet E (L4)** : 6R, Strangler Pattern, 4 vagues, 12 lots (12 attributs complets), CAPEX/OPEX/Inaction/ROI/VAN/Payback/Sensibilité, modèle hybride | **Conforme** | `rapport/chap05_sdsi.tex`, `livrables/Modele_Financier_SDSI_AUAH.xlsx`, `QA-04`, `QA-09` |
| **Volet F (L4)** : 4 instances max, RACI ≥ 5 décisions (1 A), 3 jalons permis, dérogations ≤ 12 mois, Data Owner/Steward/Custodian, rôles existants vs proposés | **Conforme** | `rapport/chap06_gouvernance.tex`, `QA-05` |
| **Livrable L5** : Modèles MEGA HOPEX (BPMN, ArchiMate, CSV) | **Partiel (bloquant externe SM-07)** | Kit XML/CSV 100 % valide (`QA-12..14`) ; import logiciel HOPEX documenté en attente (`docs/VALIDATION_HOPEX.md`) |
| **Rapport consolidé** : 40–50 pages hors annexes | **Conforme (42 pages corps)** | `rapport/Rapport_GUSI_Urbanisation_SI_AUAH.pdf` (52 p. totales : 6 liminaires, **42 corps**, 4 annexes) |
| **Soutenance L6** : 20 min + 10 min Q&R | **Conforme** | `livrables/L6_Soutenance_GUSI_AUAH.pdf`, `livrables/L6_Soutenance_GUSI_AUAH_20min.pptx`, `docs/GUIDE_SOUTENANCE_20MIN.md` |

---

## 4. Incohérences détectées et corrigées

1. **RACI Projet (`P0-01`)** : Ajout de `COPIL = A` (avec justification d'autorité) sur la ligne *État des lieux As-Is & modèles HOPEX (L2/L5)* dans `L1`, `chap01_cadrage.tex` et `auah_gusi_data.json`.
2. **Modèle financier (`P0-02`)** : Correction de l'économie OPEX 2031 (`833,4 kMAD` vs `790`), du cumul inaction 4 ans (`6 607,4 kMAD` exact), de l'économie OPEX 4 ans (`+2 127,4 kMAD`), de la VAN 5 ans à 6 % (`+422,0 kMAD` vs `+285`), du ROI 5 ans (`+21,9 %` vs `+20,8 %`) et du Payback (`4,40 ans` consolidé / `5,19 ans` budgétaire strict hors ETP vs `4,3 ans`).
3. **Flux `F04` et `F06` (`P0-03`)** : Harmonisés sur `F04 = FICHIER` et `F06 = SEMI-AUTO` avec création explicite de l'hypothèse `H-09` et clarification de `83,3 % (10/12)` manuels/fichiers vs `91,7 % (11/12)` non automatisés.
4. **Notes de risque applicatives (`P0-04`)** : `APP-04=3`, `APP-05=4`, `APP-07=3`, `APP-09=3` synchronisés entre JSON, CSV, ArchiMate, Web et Chapitre 3.
5. **Objectifs SMART (`P0-05`)** : Unification de `OBJ-3` (`< 24h` cible / `48h` légal) et `OBJ-5` (`Fin 2030 V4` avec jalons `45/100` en V1 et `55/100` en V3).
6. **Précisions chiffrées (`P2-03`)** : Taux de couverture exact `2,49 %` (`1 008,05 / 40 435,0`, arrondi à `3 %` par BROME) ; moyenne exacte BROME `49,29` (arrondie à `49/100`) ; séparation claire des dates `2019–2021` (BROME), `2026` (baseline) et `2027–2032` (SDSI et payback).
7. **Défauts visuels PDF** : Changement de police (`mathpazo` → **Latin Modern**), correction du saut de ligne `\\` dans Table 2.3, resserrage de la page de garde (1 page exacte), ajustement des colonnes de la table POS 6 niveaux et coupure de `\texttt{docs/MATRICE\_TRACABILITE.md}`.

---

## 5. Livrables créés ou mis à jour

- **Audit & Preuves** : [`docs/AUDIT_ACADEMIQUE.md`](AUDIT_ACADEMIQUE.md), [`docs/REGISTRE_SOURCES.md`](REGISTRE_SOURCES.md), [`docs/SOURCES_MANQUANTES.md`](SOURCES_MANQUANTES.md), [`docs/VALIDATION_HOPEX.md`](VALIDATION_HOPEX.md), [`docs/RAPPORT_VALIDATION_AUTO.md`](RAPPORT_VALIDATION_AUTO.md), [`docs/FINAL_READINESS_REPORT.md`](FINAL_READINESS_REPORT.md).
- **Données & Traçabilité** : [`data/auah_gusi_data.json`](../data/auah_gusi_data.json), [`data/traceability.json`](../data/traceability.json), [`docs/MATRICE_TRACABILITE.md`](MATRICE_TRACABILITE.md).
- **Modèle Financier** : [`scripts/generate_financial_model.py`](../scripts/generate_financial_model.py), [`livrables/Modele_Financier_SDSI_AUAH.xlsx`](../livrables/Modele_Financier_SDSI_AUAH.xlsx).
- **Kit MEGA HOPEX (L5)** : [`scripts/generate_hopex_kit.py`](../scripts/generate_hopex_kit.py), [`hopex/bpmn/`](../hopex/bpmn/), [`hopex/archimate/AUAH_Urbanisation_SI_ArchiMate31.xml`](../hopex/archimate/AUAH_Urbanisation_SI_ArchiMate31.xml), [`hopex/csv/`](../hopex/csv/) (6 fichiers).
- **QA & CI** : [`scripts/validate_project.py`](../scripts/validate_project.py), [`scripts/sync_web_assets.py`](../scripts/sync_web_assets.py), [`.github/workflows/validate.yml`](../.github/workflows/validate.yml).
- **Rapport & L1** : [`livrables/L1-fiche-de-cadrage.md`](../livrables/L1-fiche-de-cadrage.md), [`rapport/main.tex`](../rapport/main.tex), [`rapport/chap01_cadrage.tex`](../rapport/chap01_cadrage.tex)–[`chap07_annexes.tex`](../rapport/chap07_annexes.tex), [`rapport/Rapport_GUSI_Urbanisation_SI_AUAH.pdf`](../rapport/Rapport_GUSI_Urbanisation_SI_AUAH.pdf).
- **Soutenance 20 min (L6)** : [`rapport/soutenance_L6.tex`](../rapport/soutenance_L6.tex), [`livrables/L6_Soutenance_GUSI_AUAH.pdf`](../livrables/L6_Soutenance_GUSI_AUAH.pdf), [`livrables/L6_Soutenance_GUSI_AUAH_20min.pptx`](../livrables/L6_Soutenance_GUSI_AUAH_20min.pptx), [`docs/GUIDE_SOUTENANCE_20MIN.md`](GUIDE_SOUTENANCE_20MIN.md).
- **Atelier Web** : [`web/index.html`](../web/index.html), [`web/app.js`](../web/app.js), [`web/data.js`](../web/data.js), [`web/models.js`](../web/models.js) (7 onglets, badges preuves, fonctionnement 100 % hors ligne).

---

## 6. Résultats de vérification financière (Excel COM)

Vérifié par recalcul complet Excel COM (`351 formules`, `0 erreur`, `9/9 contrôles OK`, `r = 6 %`, valeur résiduelle `0`) :

| Cas d'analyse (2027–2032) | CAPEX (kMAD) | ROI 5 ans | VAN 5 ans (6 %) | ROI 6 ans | VAN 6 ans (6 %) | Payback simple |
|---|---|---|---|---|---|---|
| **Cas Prudent** (+10 % CAPEX, +3 % inact., 50 % gains) | 4 169,0 | -20,8 % | -961,0 | +3,0 % | -263,2 | **5,87 ans** |
| **Cas Central consolidé** (OPEX + Recettes + 2,5 ETP) | **3 790,0** | **+21,9 %** | **+422,0** | **+60,9 %** | **+1 465,1** | **4,40 ans** |
| **Vue Budgétaire Stricte** (Cash pur, hors ETP) | 3 790,0 | -5,8 % | -410,7 | +24,0 % | +385,7 | **5,19 ans** |
| **Cas Optimiste** (-5 % CAPEX, +6 % inact., +50 sinistres) | 3 600,5 | +39,5 % | +911,0 | +85,2 % | +2 070,0 | **4,07 ans** |

---

## 7. Résultats de validation des modèles

- **BPMN 2.0 (`P01`, `P02`)** : XML bien formé, IDs uniques, 2 Pools par collaboration (Externe + Interne AUAH), 2 `bpmn:messageFlow` explicites, `messageEventDefinition` valides, coordonnées `BPMN-DI` vérifiées (`QA-12 PASS`).
- **ArchiMate 3.1 (`AUAH_Urbanisation_SI_ArchiMate31.xml`)** : **47 éléments**, **44 relations** typées (`Flow`, `Serving`, `Realization`, `Access`), séparation explicite `[As-Is]` / `[To-Be]`, **2 vues graphiques** (*As-Is* et *To-Be 4 couches*), 0 référence cassée (`QA-13 PASS`).
- **CSVs (`01..06_*.csv`)** : encodage UTF-8 BOM, séparateur `;`, parité exacte avec `auah_gusi_data.json` et `traceability.json` (`QA-14 PASS`).

---

## 8. Résultats des tests automatisés et revue contradictoire (Phase 11)

- **Suite QA (`python scripts/validate_project.py`)** : **16 / 16 PASS**, code retour `0` (`docs/RAPPORT_VALIDATION_AUTO.md`).
- **Syntaxe JavaScript (`node --check`)** : `web/data.js`, `web/models.js`, `web/app.js` valides sans erreur.
- **Compilation LaTeX (`pdflatex` 2 passes)** : `0` erreur LaTeX, `0` référence indéfinie, `0` étiquette dupliquée ; inspection visuelle des PNG confirmée.
- **Revue contradictoire (14 questions de jury simulées)** : toutes les questions critiques (sources primaires, non-double comptage ETP, blocage API ROKHAS, réalisme 50 agents sans DSI, statut HOPEX, mesure post-MEP des bénéfices, correspondance d'échelles BROME/5D) disposent d'une réponse étayée par preuve ou d'une limite explicitement documentée dans [`docs/GUIDE_SOUTENANCE_20MIN.md`](GUIDE_SOUTENANCE_20MIN.md).

---

## 9. Hypothèses restantes à valider sur site (`H-01` à `H-09`)

1. `H-01` : Actualisation des données BROME 2019–2022 pour la baseline 2026 (Direction AUAH).
2. `H-02` : Confirmation sur site de l'absence en production complète des briques avancées citées dans le rapport N-1 (Audit IT).
3. `H-03` : Clé de cofinancement MATNUHPV / mutualisation réseau sur le CAPEX 3 790 kMAD (Tutelle / CA).
4. `H-04` : Signature des conventions API interministérielles avec la DGCT (ROKHAS) et l'ANCFCC.
5. `H-05` : Validation comptable du Run annuel estimé à 1 460 kMAD et de sa dérive de +5 %/an (DAAF).
6. `H-06` à `H-08` : Inventaire détaillé des progiciels/licences Archives, Comptabilité/Marchés et RH/Paie (DAAF).
7. `H-09` : Confirmation technique des modes exacts de `F04` (`FICHIER`) et `F06` (`SEMI-AUTO`) (Service IT).

---

## 10. Bloquants externes restants

- **SM-07 (Critique pour L5 natif)** : Absence locale du logiciel propriétaire **MEGA HOPEX** empêchant la génération d'un export natif `.mgr` et de captures d'écran / PDF natifs HOPEX.
- **SM-01 à SM-06 (Terrain institutionnel)** : Documents internes non publics de l'AUAH (grand livre IT, inventaire salle serveur, registre CNDP, spécifications API DGCT/ANCFCC, catalogue tarifaire DGSSI/MATNUHPV, statistiques 2024–2025).

---

## 11. Actions manuelles requises de l'équipe avant dépôt final

1. Importer `hopex/bpmn/*.bpmn`, `hopex/archimate/AUAH_Urbanisation_SI_ArchiMate31.xml` et `hopex/csv/01..06_*.csv` dans un poste disposant de **MEGA HOPEX** (en suivant [`docs/VALIDATION_HOPEX.md`](VALIDATION_HOPEX.md)) et joindre les exports PDF natifs HOPEX + captures d'écran.
2. Répéter la soutenance chronométrée de **20 minutes exactes** (Yassir 5m30, Amine 4m30, Jalal 4m30, Amal 5m30) avec test préalable de l'atelier web hors ligne (`web/index.html`) et du classeur Excel (`livrables/Modele_Financier_SDSI_AUAH.xlsx`).
3. Vérifier l'aspect visuel final des slides PowerPoint (`livrables/L6_Soutenance_GUSI_AUAH_20min.pptx`) sur le poste de soutenance.

---

## 12. Checklist de soumission

- [x] Rapport consolidé PDF conforme aux 40–50 pages hors annexes (**42 pages corps**, police Latin Modern, `booktabs` pur, logos UAE/ENSAH, 4 auteurs, sans mention de semestre)
- [x] Fiche de cadrage L1 synchronisée (RACI projet 1 seul `A` par ligne, objectifs SMART unifiés)
- [x] Modèle financier Excel 100 % formules vives vérifié sans erreur (`351 formules`, 10 onglets)
- [x] Matrice de traçabilité bout-en-bout (`data/traceability.json` + `docs/MATRICE_TRACABILITE.md`)
- [x] Registres des sources vérifiées (`docs/REGISTRE_SOURCES.md`) et sources manquantes (`docs/SOURCES_MANQUANTES.md`)
- [x] Kit MEGA HOPEX standardisé validé XML/sémantique (2 BPMN multi-pools, 1 ArchiMate 2 vues, 6 CSV)
- [x] Validation QA automatisée `16/16 PASS` (`python scripts/validate_project.py`) + GitHub Actions
- [x] Atelier web interactif 7 onglets synchronisé et fonctionnel hors ligne
- [x] Dossier de soutenance officiel 20 min + 10 min Q&R (Beamer + PPTX 20 min + Guide 4 orateurs & 20 Q&R)
- [ ] Import manuel dans le logiciel MEGA HOPEX et ajout des captures/PDF natifs (action équipe `SM-07`)

---

## 13. Estimation de note académique (non officielle, fondée sur les preuves)

- **En l'état actuel (avant import manuel dans le logiciel MEGA HOPEX)** : **18,5 / 20** (estimation non officielle). La rigueur méthodologique (100 % des volets A–F, formules vérifiées, Excel 351 formules sans double comptage, traçabilité complète, transparence exemplaire sur les preuves et hypothèses, QA automatisée) mérite la tranche d'excellence, avec une retenue prudente de `0,5 à 1,0 point` tant que l'export natif issu d'une instance réelle MEGA HOPEX (`SM-07`) n'est pas joint.
- **Après exécution de l'import manuel MEGA HOPEX et soutenance maîtrisée de 20 min** : **19,25 – 19,5 / 20** (estimation non officielle).
