# Registre Final des Corrections — Audit Défense Académique (`cadastre-si`)

**Date d'audit** : 14 décembre 2026  
**Périmètre** : Ensemble du dépôt `cadastre-si` — sources LaTeX (`rapport/`), données canoniques (`data/auah_gusi_data.json`, `data/traceability.json`), modèle financier Excel (`livrables/Modele_Financier_SDSI_AUAH.xlsx`), kit MEGA HOPEX (`hopex/`), présentations (`livrables/L6_Soutenance_GUSI_AUAH.pdf`, `livrables/L6_Soutenance_GUSI_AUAH_20min.pptx`), guide oral (`docs/GUIDE_SOUTENANCE_20MIN.md`), documentation (`README.md`, `docs/`, `livrables/L1-fiche-de-cadrage.md`), scripts (`scripts/`) et atelier web (`web/`).  
**Sources primaires vérifiées** : `BROME_Rapport diagnostique - V6 - VF_251121_223712.pdf` (MATNUHPV / BROME v6.1, 19 avril 2024, 183 p.), Décret n° 2-03-221 (organigramme AUAH), Décret n° 2-18-577 (RGC, art. 6–9), Lois marocaines n° 09-08, 05-20 (+ Décret 2-21-406), 43-20, 69-99, 55-19, 66-12, et cours/TDs du Pr. Redouan ABAKOUY.

---

## Synthèse par statut

| Classification | Nombre | Identifiants |
|---|---:|---|
| **CONFIRMED ERROR → RESOLVED** | 4 | `AUD-01`, `AUD-02`, `AUD-03`, `AUD-16` |
| **INCONSISTENCY → RESOLVED** | 4 | `AUD-06`, `AUD-12`, `AUD-17`, `AUD-18` |
| **UNSUPPORTED CLAIM → RESOLVED** | 3 | `AUD-04`, `AUD-07`, `AUD-08` |
| **METHODOLOGICAL WEAKNESS → RESOLVED** | 4 | `AUD-05`, `AUD-09`, `AUD-10`, `AUD-11` |
| **ALREADY CORRECT** | 2 | `AUD-13`, `AUD-14` |
| **SOURCE VERIFICATION REQUIRED (Blocage externe documenté)** | 1 | `AUD-15` |

---

## Registre détaillé des corrections (`AUD-01` à `AUD-18`)

### AUD-01 — Incohérence arithmétique `45 % (8/11)` sur les e-services (`OBJ-3` / `KPI-09`)
- **Classification** : `CONFIRMED ERROR` → `RESOLVED`
- **Sévérité** : `P0 - Critique`
- **Énoncé original** : `45 % (8/11) e-services` (`rapport/chap01_cadrage.tex:59`, `data/auah_gusi_data.json:65`, `web/data.js:71`) et `45 % (est.)` dans `KPI-09` sans lien explicite avec `8/11`.
- **Raison** : $8 / 11 \times 100 = 72,727\ldots\% \neq 45\%$. La source BROME (v6.1, p. 31, Figure 12) recense exactement **8 services présents sur 11** sur `auah.ma` (`72,7 %`), en précisant qualitativement que la plupart des portails ne sont pas dématérialisés de bout en bout. Le `45 %` était une estimation de parcours complets amalgamée à tort avec `(8/11)`.
- **Énoncé corrigé** : `72,7 % (8/11) d'e-services déclarés sur auah.ma (parcours non intégralement bout-en-bout, BROME p. 31)`. Le jalon `45/100` de Culture Digitale (`OBJ-5`/`KPI-08`) est préservé intact.
- **Source justificative** : `BROME_Rapport diagnostique - V6 - VF_251121_223712.pdf`, p. 31.
- **Fichiers modifiés** : `data/auah_gusi_data.json`, `rapport/chap01_cadrage.tex`, `livrables/L1-fiche-de-cadrage.md`, `docs/GUIDE_SOUTENANCE_20MIN.md`, `web/data.js`, `hopex/csv/05_indicateurs_gouvernance_KPI.csv`.
- **Validation** : Test de non-régression `QA-17` dans `scripts/validate_project.py` + recompilation LaTeX.
- **Incertitude résiduelle** : Le taux exact de parcours réellement bout-en-bout sur `auah.ma` (sans rupture papier) devra être audité au lancement du lot `L08`.

---

### AUD-02 — Taux de couverture propre (`2,493 %` vs `3 %` BROME) et terminologie « autonomie financière »
- **Classification** : `CONFIRMED ERROR` → `RESOLVED`
- **Sévérité** : `P0 - Critique`
- **Énoncé original** : `2,49 %, arrondi à 3 % par BROME, dernier rang national avec plus de 97 % de dépendance aux subventions de l'État` (`chap01_cadrage.tex:29`, `main.tex:240`, `soutenance_L6.tex:150`, `L1-fiche-de-cadrage.md:19`, `GUIDE_SOUTENANCE_20MIN.md:33`, `REGISTRE_SOURCES.md:35`, `generate_financial_model.py:112`).
- **Raison** : $1\,008,05 / 40\,435,0 \times 100 = 2,493\%$. Or `3 %` **n'est pas** l'arrondi mathématique conventionnel de `2,49 %` (qui arrondit à `2 %` à l'entier ou `2,5 %` au dixième). De plus, le terme « taux de couverture du budget par les recettes propres » est financièrement plus exact que « autonomie financière » (qui désigne le statut juridique de l'établissement public, Dahir 1-93-51). Enfin, le solde budgétaire ne doit pas être présenté sans preuve comme financé exclusivement par subventions d'État.
- **Énoncé corrigé** : Distinction explicite entre le **taux de couverture calculé indépendamment** (`2,49 %`, exact `2,493 %` sur la moyenne 2019–2021) et le **taux publié par BROME p. 25 (`3 %`, écart de +0,51 pt non expliqué dans la source)**, avec formulation « financement majoritaire par dotations publiques et autres ressources budgétaires ».
- **Source justificative** : BROME v6.1 p. 18 (`1 008,05 kDH`), p. 22 (`40 435,0 kDH`), p. 25 (`3 %`).
- **Fichiers modifiés** : `data/auah_gusi_data.json`, `scripts/generate_financial_model.py`, `rapport/chap01_cadrage.tex`, `rapport/chap05_sdsi.tex`, `rapport/chap07_annexes.tex`, `rapport/main.tex`, `rapport/soutenance_L6.tex`, `livrables/L1-fiche-de-cadrage.md`, `docs/GUIDE_SOUTENANCE_20MIN.md`, `docs/REGISTRE_SOURCES.md`, `docs/socle-factuel-auah.md`.
- **Validation** : Test `QA-17` vérifiant l'absence de `arrondi à 3 %` + recalcul Excel (`Hypotheses!C24 = 2,49 %`).
- **Incertitude résiduelle** : La formule exacte ayant conduit BROME à afficher `3 %` en p. 25 (arrondi plafond ou budget spécifique 2021) n'est pas publiée dans le rapport BROME.

---

### AUD-03 — Classification des 12 flux applicatifs (`83,3 %` manuels/fichiers vs `91,7 %` non automatisés)
- **Classification** : `CONFIRMED ERROR` → `RESOLVED`
- **Sévérité** : `P0 - Critique`
- **Énoncé original** : `83 % de flux non automatisés` (`rapport/chap03_diagnostic.tex:28`, `rapport/soutenance_L6.tex:117`).
- **Raison** : Sur 12 flux (`6` manuels = `50 %`, `4` fichiers = `33,33 %`, `1` semi-auto = `8,33 %`, `1` auto = `8,33 %`), les flux manuels ou par fichiers représentent **10/12 = `83,33 %`**, tandis que les flux non entièrement automatisés représentent **11/12 = `91,67 %`**.
- **Énoncé corrigé** : Distinction systématique `83,3 % (10/12) manuels ou par fichiers` vs `91,7 % (11/12) non entièrement automatisés`, en préservant l'hypothèse `H-09` (`F04 = FICHIER`, `F06 = SEMI-AUTO`).
- **Source justificative** : `data/auah_gusi_data.json` (`flows_as_is`) & `hopex/csv/02_flux_interfaces_AsIs_ToBe.csv`.
- **Fichiers modifiés** : `rapport/chap03_diagnostic.tex`, `rapport/soutenance_L6.tex`.
- **Validation** : `QA-03` + `QA-14` + `QA-17`.
- **Incertitude résiduelle** : `H-09` (`F04`, `F06`) reste une hypothèse de travail jusqu'à l'audit technique des interfaces.

---

### AUD-04 — Interprétation des recettes potentielles sur avis défavorables (`203 121,19 MAD/an`) et scénario `0 kMAD`
- **Classification** : `UNSUPPORTED CLAIM` → `RESOLVED`
- **Sévérité** : `P1 - Majeur`
- **Énoncé original** : Qualifié de « manque à gagner annuel mesuré par BROME » (`chap02_existant.tex:110`, `GUIDE_SOUTENANCE_20MIN.md:44`, `REGISTRE_SOURCES.md:36`, `generate_financial_model.py:107`, `soutenance_L6.tex:189`, `chap07_annexes.tex:67`), sans scénario de sensibilité en cas de non-réalisation.
- **Raison** : BROME p. 25 présente ce chiffre explicitement comme une **simulation 2021 de revenus additionnels probables** conditionnée à une évolution réglementaire et tarifaire (paiement préalable / facturation des avis défavorables par le Conseil d'Administration et le MATNUHPV). Ce n'est ni une créance acquise ni un revenu garanti.
- **Énoncé corrigé** : Requalifié partout en **« recettes propres additionnelles potentielles estimées par BROME (203,12 kMAD/an, simulation 2021), sous réserve de validation réglementaire, tarifaire et opérationnelle »**. Ajout de deux nouveaux scénarios à formules vives dans le modèle financier :
  - **Sans recettes défavorables — Vue économique (`0 rev., +2,5 ETP`)** : ROI 5a `+5,83 %`, VAN 5a `-61,27 kMAD`, ROI 6a `+39,51 %`, VAN 6a `+838,64 kMAD`, Payback **`4,81 ans`**.
  - **Sans recettes défavorables — Cash pur (`0 rev., 0 ETP`)** : ROI 5a `-21,88 %`, VAN 5a `-893,91 kMAD`, ROI 6a `+2,57 %`, VAN 6a `-240,73 kMAD`, Payback **`5,89 ans`**.
- **Source justificative** : BROME v6.1 p. 25 ; recalcul indépendant vérifié dans `Modele_Financier_SDSI_AUAH.xlsx` (`Sensibilite_3Cas`, lignes 9–10).
- **Fichiers modifiés** : `scripts/generate_financial_model.py`, `livrables/Modele_Financier_SDSI_AUAH.xlsx`, `data/auah_gusi_data.json`, `rapport/chap02_existant.tex`, `rapport/chap05_sdsi.tex`, `rapport/chap07_annexes.tex`, `rapport/soutenance_L6.tex`, `docs/GUIDE_SOUTENANCE_20MIN.md`, `docs/REGISTRE_SOURCES.md`, `web/index.html`, `web/data.js`.
- **Validation** : Recalcul Excel COM (`EXCEL_RECALC_OK`), `QA-09`, `QA-17`.
- **Incertitude résiduelle** : Soumis à délibération du Conseil d'Administration, accord de tutelle MATNUHPV et taux de recouvrement effectif.

---

### AUD-05 — Inventaire technologique et justification méthodologique de `H-02`
- **Classification** : `METHODOLOGICAL WEAKNESS` → `RESOLVED`
- **Sévérité** : `P1 - Majeur`
- **Énoncé original** : `Contradiction directe / incompatibilité avec le score Technologie BROME (43/100) et l'absence de salle normée` (`chap07_annexes.tex:45`, `data/auah_gusi_data.json:959`, `docs/socle-factuel-auah.md:8,80`, `docs/GUIDE_SOUTENANCE_20MIN.md:39`, `docs/REGISTRE_SOURCES.md:45`).
- **Raison** : L'absence de preuve n'est pas la preuve de l'absence : un score de maturité de 43/100, une salle serveur non normée ou l'absence d'intégration ROKHAS ne démontrent pas l'absence en production d'un ESB, de WSO2, Keycloak, Zabbix, Pentaho ou Odoo.
- **Énoncé corrigé** : Reclassé en **« Présence et niveau de déploiement en production non confirmés — à vérifier par audit technique (`H-02`) »** avec justification méthodologique rigoureuse.
- **Source justificative** : Principe méthodologique d'audit technique contradictoire (Pr. ABAKOUY).
- **Fichiers modifiés** : `data/auah_gusi_data.json`, `rapport/chap07_annexes.tex`, `docs/socle-factuel-auah.md`, `docs/REGISTRE_SOURCES.md`, `docs/GUIDE_SOUTENANCE_20MIN.md`, `web/data.js`.
- **Validation** : Revue textuelle + synchronisation `web/data.js`.
- **Incertitude résiduelle** : À lever obligatoirement par inventaire technique sur site (`SM-02`).

---

### AUD-06 — Attribution temporelle des données historiques BROME
- **Classification** : `INCONSISTENCY` → `RESOLVED`
- **Sévérité** : `P1 - Majeur`
- **Énoncé original** : Données BROME parfois présentées comme « indicateurs établis en 2024 » ou « référence 2026 » sans distinguer date de publication, période financière et date d'observation.
- **Raison** : Le rapport BROME v6.1 a été publié le **19 avril 2024**, mais repose sur les exercices financiers **2019–2021**, une simulation défavorables **2021** et une entrevue AUAH / inventaire matériel de **2022** (28/10/2022, p. 7 & p. 33).
- **Énoncé corrigé** : Formulation explicite **« Baseline de travail 2026 construite à partir des données historiques BROME (2019–2022, publiées en avril 2024), sous réserve d'actualisation »** et séparation des métadonnées dans `data/auah_gusi_data.json`.
- **Source justificative** : BROME v6.1 p. 7, 18, 22, 25, 33, 40–54.
- **Fichiers modifiés** : `data/auah_gusi_data.json`, `rapport/chap01_cadrage.tex`, `rapport/chap07_annexes.tex`, `livrables/L1-fiche-de-cadrage.md`, `docs/GUIDE_SOUTENANCE_20MIN.md`.
- **Validation** : Revue croisée `data/auah_gusi_data.json` ↔ rapport ↔ guides.
- **Incertitude résiduelle** : Actualisation 2024–2026 requise au lancement (`SM-06`).

---

### AUD-07 — Vérification du cadre légal marocain (délai NR, Loi 43-20 / 69-99, Lois 09-08, 05-20, 55-19, 66-12)
- **Classification** : `UNSUPPORTED CLAIM` → `RESOLVED`
- **Sévérité** : `P1 - Majeur`
- **Énoncé original** : « délai légal impératif de 48 heures » sans référence réglementaire précise ; « archivage probant en GED (10 ans) » accolé directement à la seule Loi 43-20.
- **Raison** :
  - **Note de Renseignements Urbanistiques** : Le **Décret n° 2-18-577 du 12 juin 2019** approuvant le Règlement Général de Construction (RGC, art. 6–9) fixe un délai maximal de **2 jours ouvrables (48 heures ouvrées)** à compter du dépôt d'un dossier complet (et non 48 h calendaires). L'objectif `< 24 h` est un **objectif de niveau de service (SLO) proposé par le projet**.
  - **Archivage 10 ans et Loi 43-20** : La **Loi n° 43-20** (Dahir n° 1-20-100) encadre la signature électronique (simple/avancée/qualifiée via prestataire agréé DGSSI), l'horodatage et la préservation cryptographique dans le temps ; la durée de conservation de référence de **10 ans** relève de la **Loi n° 69-99 relative aux archives** et des obligations comptables/commerciales marocaines.
  - **Loi 05-20 & Décret n° 2-21-406 (DGSSI)** : Applicables explicitement aux établissements publics (EEP), imposant PSSI, classification des actifs, audits, notification d'incidents et hébergement Cloud souverain qualifié DGSSI pour les données sensibles.
  - **Loi 09-08 (CNDP)** : Déclaration préalable ou autorisation préalable (données sensibles / transfert hors Maroc).
  - **Loi 55-19** & **Loi 66-12** : Simplification des procédures administratives et contrôle/répression des infractions d'urbanisme.
- **Fichiers modifiés** : `rapport/chap01_cadrage.tex`, `rapport/chap02_existant.tex`, `rapport/chap05_sdsi.tex`, `rapport/chap06_gouvernance.tex`, `rapport/chap07_annexes.tex`, `data/auah_gusi_data.json`, `data/traceability.json`, `livrables/L1-fiche-de-cadrage.md`, `docs/REGISTRE_SOURCES.md`, `docs/GUIDE_SOUTENANCE_20MIN.md`, `scripts/generate_hopex_kit.py`, `web/index.html`, `web/data.js`, `web/models.js`.
- **Validation** : Vérification sur textes marocains en vigueur + régénération HOPEX/web/LaTeX.
- **Incertitude résiduelle** : Le taux initial réel de déclarations CNDP de l'AUAH (`15 %` estimé) reste à auditer (`SM-03`).

---

### AUD-08 — Interprétation des limitations de ROKHAS (API et archives 6 mois)
- **Classification** : `UNSUPPORTED CLAIM` → `RESOLVED`
- **Sévérité** : `P1 - Majeur`
- **Énoncé original** : « n'offre aucune interface applicative » et « l'accès aux archives ROKHAS expire au bout de 6 mois » / « dont les archives expirent après 6 mois » (`chap01_cadrage.tex:22`, `GUIDE_SOUTENANCE_20MIN.md:44`).
- **Raison** : BROME p. 30 indique littéralement : *« Manque d'un système d'interfaçage de la plateforme ROKHAS avec les systèmes d'information des agences urbaines »* et *« Les agents rencontrent des limitations pour accéder à l'archive des dossiers instruits sur ROKHAS qui est limité à 6 mois »*. Cela établit une **absence d'API mise à disposition des AU dans le cadre actuel** et une **restriction d'accès à 6 mois**, et non une inexistence absolue d'API ni une suppression des archives après 6 mois.
- **Énoncé corrigé** : Distinction rigoureuse entre absence d'API mise à disposition dans le cadre conventionnel actuel, restriction d'accès aux archives à 6 mois (sans affirmer leur suppression), et dépendance explicite aux conventions institutionnelles (DGCT / ANCFCC).
- **Source justificative** : BROME v6.1 p. 30.
- **Fichiers modifiés** : `rapport/chap01_cadrage.tex`, `rapport/chap02_existant.tex`, `docs/GUIDE_SOUTENANCE_20MIN.md`.
- **Validation** : Test de non-régression `QA-17`.
- **Incertitude résiduelle** : Spécifications techniques et calendrier d'ouverture d'API dépendent de la DGCT (`SM-04`).

---

### AUD-09 — Audit complet des calculs financiers et statut du taux d'actualisation (6 %)
- **Classification** : `METHODOLOGICAL WEAKNESS` → `RESOLVED`
- **Sévérité** : `P1 - Majeur`
- **Énoncé original** : Taux d'actualisation `6 %` présenté comme « taux de référence secteur public marocain » sans mentionner qu'il s'agit d'une hypothèse de modélisation.
- **Raison** : Tous les calculs centraux sont mathématiquement exacts (recalcul indépendant vérifié : Inaction 4a `6 607,42 kMAD`, OPEX S2 4a `4 480,00 kMAD`, Économie OPEX 4a `2 127,42 kMAD`, CAPEX `3 790,00` / `4 169,00 kMAD` avec 10 % réserve, Central 5a ROI `+21,90 %` / VAN `+421,95 kMAD` / PB `4,40 ans`, Cash pur 5a ROI `-5,80 %` / PB `5,19 ans` / 6a ROI `+24,01 %`), sans double comptage entre économies OPEX et productivité ETP. En revanche, le taux de `6 %` doit être qualifié explicitement d'**hypothèse de modélisation financière**.
- **Énoncé corrigé** : Qualification explicite de `r = 6 %` comme hypothèse de modélisation, exposition transparente des scénarios négatifs (Prudent, Cash pur 5 ans, Sans recettes défavorables).
- **Fichiers modifiés** : `scripts/generate_financial_model.py`, `livrables/Modele_Financier_SDSI_AUAH.xlsx`, `data/auah_gusi_data.json`, `rapport/chap05_sdsi.tex`, `docs/GUIDE_SOUTENANCE_20MIN.md`.
- **Validation** : Recalcul Python indépendant + Excel COM + `QA-09`.
- **Incertitude résiduelle** : Dépend du grand livre comptable IT DAAF (`SM-01`).

---

### AUD-10 — Interprétation de la productivité (`2,5 ETP` / `350 kMAD/an`)
- **Classification** : `METHODOLOGICAL WEAKNESS` → `RESOLVED`
- **Sévérité** : `P2 - Modéré`
- **Énoncé original** : « perte de productivité estimée à 2,5 ETP/an » pouvant être confondue avec une économie de masse salariale.
- **Énoncé corrigé** : Formulation explicite indiquant que `2,5 ETP` (`350 kMAD/an`) représentent une **capacité de travail libérée et réallouée** (gain d'opportunité économique, non encaissé en trésorerie et n'impliquant aucune suppression de postes), maintenue strictement séparée des flux budgétaires cash.
- **Fichiers modifiés** : `data/auah_gusi_data.json`, `scripts/generate_financial_model.py`, `rapport/chap02_existant.tex`, `rapport/chap05_sdsi.tex`, `docs/GUIDE_SOUTENANCE_20MIN.md`.
- **Validation** : Vérification anti-double comptage dans `CashFlows_TCO` (ligne 10 cash vs ligne 16 consolidé).
- **Incertitude résiduelle** : Volume exact d'heures de ressaisie à mesurer lors de l'audit terrain (`SM-06`).

---

### AUD-11 — Distinction RUN / BUILD vs CAPEX / OPEX et périmètre des `1 460 kMAD`
- **Classification** : `METHODOLOGICAL WEAKNESS` → `RESOLVED`
- **Sévérité** : `P1 - Majeur`
- **Énoncé original** : `1 460 kMAD` parfois évoqué sans préciser qu'il s'agit uniquement du périmètre opérationnel applicatif estimé (14 applications), et sans poser formellement la frontière conceptuelle entre RUN/BUILD (finalité) et CAPEX/OPEX (classification comptable).
- **Énoncé corrigé** : Distinction explicite RUN/BUILD (finalité de dépense) vs CAPEX/OPEX (nature budgétaire/comptable), confirmation arithmétique de la part support (`APP-09` à `APP-13` = `495 kMAD` = `33,90 %` de `1 460 kMAD`), et précision que `1 460 kMAD` couvre le périmètre applicatif estimé (`H-05`) et non l'ensemble du budget IT.
- **Fichiers modifiés** : `rapport/chap05_sdsi.tex`, `rapport/chap07_annexes.tex`, `rapport/main.tex`, `data/auah_gusi_data.json`.
- **Validation** : Recalcul Python (`85 + 70 + 180 + 95 + 65 = 495 kMAD`, `495 / 1460 = 33,90 %`).
- **Incertitude résiduelle** : Grand livre budgétaire IT DAAF manquant (`SM-01`).

---

### AUD-12 — Définitions complètes des KPIs et cohérence des dénominateurs (`KPI-01` à `KPI-10`)
- **Classification** : `INCONSISTENCY` → `RESOLVED`
- **Sévérité** : `P1 - Majeur`
- **Énoncé original** : Les 10 KPIs dans `data/auah_gusi_data.json` ne contenaient pas les champs normalisés `numerator`, `denominator`, `unit`, `data_source`, `acceptance_criteria`, et `KPI-01` mélangeait implicitement le dénominateur As-Is (12 flux inventoriés) et le dénominateur cible (flux critiques).
- **Énoncé corrigé** : Enrichissement complet des 10 KPIs (`KPI-01`..`KPI-10`) avec numérateur, dénominateur explicite, unité, baseline, cible, fréquence, source de données, responsable (distinguant rôles proposés) et critère d'acceptation.
- **Fichiers modifiés** : `data/auah_gusi_data.json`, `web/data.js`, `hopex/csv/05_indicateurs_gouvernance_KPI.csv`.
- **Validation** : `QA-10`, `QA-11`, `QA-14`, `QA-15`.
- **Incertitude résiduelle** : Baselines estimées (`KPI-02`, `KPI-03`, `KPI-04`, `KPI-07`) à confirmer au démarrage V1.

---

### AUD-13 — Audit des matrices RACI (Projet et Gouvernance cible)
- **Classification** : `ALREADY CORRECT` (renforcement du contrôle automatisé `QA-05`)
- **Sévérité** : `Info - Conforme`
- **Constat** : Les deux matrices (`raci_project` 6 lignes, `raci` 6 lignes) respectent déjà strictement `1 seul A` et `>= 1 R` sur chaque ligne, préservent la correction As-Is (`Sponsor=I, COPIL=A, Équipe Urba=R, IT=R, Métiers=C`), et `chap06_gouvernance.tex` (Section 6.2.1) distingue explicitement les rôles existants (Décret n° 2-03-221) des rôles cibles proposés/mutualisés (`RSSI`, `DPO`, `Comité d'Architecture`).
- **Amélioration appliquée** : `QA-05` dans `scripts/validate_project.py` vérifie désormais à la fois `count(A) == 1` ET `count(R) >= 1` sur chaque ligne.

---

### AUD-14 — Sémantique BPMN 2.0, ArchiMate 3.1 et distinction avis AUAH vs autorisation communale
- **Classification** : `ALREADY CORRECT` (précision ajoutée sur la décision finale en `chap02_existant.tex` & `GUIDE_SOUTENANCE_20MIN.md`)
- **Sévérité** : `Info - Conforme`
- **Constat** : Les deux fichiers BPMN (`P01`, `P02`) respectent la séparation multi-pools avec `messageFlow` inter-participants, `sequenceFlow` intra-processus, passerelles XOR valides et références DI intègres (`QA-12 PASS`). Le modèle ArchiMate 3.1 (47 éléments, 44 relations, 2 vues) passe `QA-13 PASS`. Précision ajoutée en Ch. 2 et dans le guide oral que l'AUAH émet un **avis conforme** tandis que l'**autorisation administrative finale de construire** relève du président de la commune.

---

### AUD-15 — Livrables MEGA HOPEX natifs (blocage environnemental transparent)
- **Classification** : `SOURCE VERIFICATION REQUIRED` (Blocage externe maintenu et documenté)
- **Sévérité** : `P1 - Blocage externe`
- **Constat** : Le logiciel propriétaire **MEGA HOPEX** n'est pas installé dans cet environnement (`hopex : MISSING`). Les livrables présents dans `hopex/` sont des **fichiers d'échange conformes aux standards ouverts** (BPMN 2.0 XML+DI, ArchiMate 3.1 Open Exchange XML, 6 CSV UTF-8 BOM) et **non** des artefacts natifs `.mgr` validés par import réel.
- **Action** : Maintien de la transparence stricte (`chap07_annexes.tex`, `docs/VALIDATION_HOPEX.md`, `README.md`, `docs/SOURCES_MANQUANTES.md` `SM-07`). Aucun fichier natif ni capture d'écran HOPEX n'a été inventé. La procédure d'importation pas-à-pas reste disponible dans `docs/guide-mega-hopex.md` et `docs/VALIDATION_HOPEX.md`.

---

### AUD-16 — Validation des écarts de capacités (`Gap = Importance − Maturité`) dans `validate_project.py`
- **Classification** : `CONFIRMED ERROR` → `RESOLVED`
- **Sévérité** : `P1 - Majeur`
- **Énoncé original** : `scripts/validate_project.py:67` imposait `(c["importance"] - c["maturity"]) >= 0`, rejetant à tort tout écart négatif.
- **Raison** : Selon la méthode du Pr. ABAKOUY (`TD4 Ex 1.2`), un écart négatif (`Maturité > Importance`) est mathématiquement valide et identifie une capacité sur-dotée.
- **Énoncé corrigé** : `QA-02` valide désormais `1 <= importance <= 5`, `1 <= maturity <= 5` et `-4 <= (importance - maturity) <= 4`.
- **Fichiers modifiés** : `scripts/validate_project.py`.

---

### AUD-17 — Interprétation de la complexité « spaghetti » ($91 \to 14$, $-84,6\%$)
- **Classification** : `INCONSISTENCY` → `RESOLVED`
- **Sévérité** : `P2 - Modéré`
- **Énoncé original** : Présenté comme une réduction directe de 91 à 14 liaisons sans rappeler explicitement que 91 est un **plafond théorique** vs **12 flux actuellement inventoriés**, ni que le bus central introduit ses propres exigences de gouvernance et de sécurité.
- **Énoncé corrigé** : Distinction explicite entre borne topologique théorique ($14 \times 13 / 2 = 91$ vs $14$, soit $-84,6\%$) et inventaire réel (`12` flux `F01`–`F12`), assortie d'une mise en garde sur les exigences de sécurité, haute disponibilité et gouvernance du bus.
- **Fichiers modifiés** : `rapport/chap03_diagnostic.tex`, `rapport/chap04_architecture_cible.tex`, `rapport/soutenance_L6.tex`.

---

### AUD-18 — Lien Markdown cassé (`QA-16`) vers l'ancienne présentation 15 minutes supprimée
- **Classification** : `INCONSISTENCY` → `RESOLVED`
- **Sévérité** : `P1 - Majeur`
- **Énoncé original** : `README.md:20` et `docs/GUIDE_SOUTENANCE_20MIN.md:8` référençaient encore `Presentation_GUSI_AUAH_15min.pptx`, supprimé par le commit `ded0dfb`, provoquant l'échec de `QA-16`.
- **Énoncé corrigé** : Suppression du lien mort dans `README.md`, ajout du lien vers `docs/FINAL_CORRECTION_REGISTER.md`, et clarification dans `docs/GUIDE_SOUTENANCE_20MIN.md` que le seul format officiel est `20 min + 10 min Q&R`.
- **Fichiers modifiés** : `README.md`, `docs/GUIDE_SOUTENANCE_20MIN.md`.
- **Validation** : `QA-16 PASS` (0 lien cassé).

---

## Blocages externes résiduels (hors périmètre reproductible sans accès externe)

1. **Instance MEGA HOPEX (`SM-07`)** : Import natif des fichiers `hopex/` et export PDF natif à exécuter sur un poste disposant d'une licence MEGA HOPEX avant soutenance.
2. **Audit terrain & données internes AUAH (`SM-01`, `SM-02`, `SM-03`, `SM-06`)** : Grand livre IT DAAF, inventaire salle serveur (`H-02`, `H-09`), récépissés CNDP et statistiques opérationnelles 2024–2026.
3. **Conventions institutionnelles & tarifaires (`SM-04`, `SM-05`, `H-03`, `H-04`)** : Conventions API DGCT (`rokhas.ma`) et ANCFCC, qualification Cloud DGSSI, cofinancement MATNUHPV et validation tarifaire des avis défavorables.
