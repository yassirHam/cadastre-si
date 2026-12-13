# Audit Académique et Méthodologique — Projet Cadastre-SI (GUSI AUAH)

**Date de l'audit** : Baseline d'audit pré-remédiation (référentiel `cadastre-si`, commit de référence `f64b1b5`)  
**Périmètre** : Ensemble du dépôt `CadastreSI` (sources primaires PDF, `data/auah_gusi_data.json`, `docs/`, `livrables/`, `rapport/`, `hopex/`, `scripts/`, `web/`, présentations PPTX et Beamer)  
**Référentiel d'autorité** : Cahier des charges `Projet_GUSI_Urbanisation_SI_Agences_Urbaines.pdf`, cours de Pr. Redouan ABAKOUY (`Cours_Gouvernance_Urbanisation`, `Cours Cartographie des SI`, TD2–TD4), rapport national `BROME v6.1` (19 avril 2024), organigramme AUAH (`Décret n° 2-03-221`) et `Rapport Cartographie de SI AUAH.pdf`.

---

## 1. Évaluation initiale du projet

Avant remédiation, le projet présente déjà une base documentaire et technique dense (rapport LaTeX de 47 pages, kit MEGA HOPEX généré par script, atelier web interactif, diaporama Beamer et diaporama PowerPoint 15 min). Toutefois, un audit contradictoire ligne par ligne met en évidence **6 bloquants critiques (P0)** et **7 corrections académiques majeures (P1)** qui fragiliseraient la note devant un jury exigeant :

- **Ruptures de cohérence inter-livrables** : objectifs SMART divergents entre L1 et le rapport (`< 48h` vs `< 24h`, Vague 3 vs Vague 4), inversion de qualification des flux `F04` et `F06` entre JSON et Chapitre 2, écarts de notes de risque sur 4 applications (`APP-04`, `APP-05`, `APP-07`, `APP-09`) entre le JSON canonique et le Chapitre 3.
- **Défaut méthodologique RACI** : une activité de la matrice RACI projet (`L1` et `Chapitre 1`) ne comporte aucun rôle `A` (*Accountable*), en violation directe de la règle absolue du cours (`1 seul A par ligne`).
- **Erreurs et opacités de calcul financier** : l'économie OPEX de 2031 (`790 kMAD` au lieu de `833/834 kMAD`), le Payback (`4,3 ans` annoncés contre `4,40–4,41 ans` réels) et la VAN à 6 % (`+285 kMAD` annoncés contre `+390 à +423 kMAD` selon les flux exacts) ne sont pas reproductibles à l'identique ; aucun classeur Excel à formules vives n'existe ; les gains budgétaires directs et la valorisation de productivité (2,5 ETP) sont agrégés sans séparation explicite ni analyse 3 cas (prudent / central / optimiste).
- **Lacunes de couverture du cahier des charges** : absence de `Vue Fonctionnelle` autonome dans l'état des lieux (Volet B), absence d'une table stricte des 6 niveaux d'urbanisation POS (`SI → Zones → Quartiers → Îlots → Blocs → Composants`), absence de registre de traçabilité bout-en-bout, absence de registre structuré des sources primaires avec pages vérifiées, sémantique BPMN perfectible sur `P01` et `P02` (acteurs externes placés en couloirs internes plutôt qu'en *Pools* externes reliés par *Message Flows*), et présentation PPTX calibrée à 15 minutes au lieu des **20 minutes + 10 minutes de Q&R** prescrites à la page 5 du cahier des charges.
- **Absence de validation automatisée et de statut explicite HOPEX** : aucun script de contrôle qualité CI/QA (`scripts/validate_project.py`), et absence de document `docs/VALIDATION_HOPEX.md` distinguant honnêtement le kit d'import standardisé de la validation native dans le logiciel MEGA HOPEX (non installé localement).

---

## 2. Inventaire des livrables existants (état initial)

| Artefact | Chemin | Version / État initial | Statut d'autorité |
|---|---|---|---|
| Spécification module | `Projet_GUSI_Urbanisation_SI_Agences_Urbaines.pdf` | 5 pages (Pr. ABAKOUY) | Source primaire (non versionnée Git) |
| Diagnostic BROME | `BROME_Rapport diagnostique - V6 - VF_251121_223712.pdf` | v6.1, 183 pages, 19 avril 2024 | Source primaire (non versionnée Git) |
| Organigramme AUAH | `Organigramme de l'Agence Urbaine d'Al Hoceima.pdf` | 11 pages scannées (Décret 2-03-221) | Source primaire (non versionnée Git) |
| Cartographie N-1 | `Rapport Cartographie de SI AUAH.pdf` | 87 pages, 5 MCD, 19 processus | Source primaire étudiante (avec biais H-02) |
| Donnée canonique | `data/auah_gusi_data.json` | 14 apps, 12 flux, 10 caps, 12 lots | Source de vérité machine (à compléter) |
| Livrable L1 autonome | `livrables/L1-fiche-de-cadrage.md` | 175 lignes | Désynchronisé avec Chapitre 1 (RACI, OBJ-3/5) |
| Rapport consolidé | `rapport/Rapport_GUSI_Urbanisation_SI_AUAH.pdf` | 47 pages totales (**39 p. corps hors annexes**) | 1 page sous le plancher 40–50 p. hors annexes |
| Kit MEGA HOPEX (L5) | `hopex/{bpmn,archimate,csv}` | 2 BPMN, 1 ArchiMate (44 él., 20 rel.), 5 CSV | Standards XML valides mais Pools BPMN & F04/F06 à corriger |
| Soutenance Beamer (L6) | `livrables/L6_Soutenance_GUSI_AUAH.pdf` | 14 diapositives (plan 20 min) | Chiffres financiers à synchroniser |
| Soutenance PPTX 15 min | `Presentation_GUSI_AUAH_15min.pptx` | 18 slides (15 + 3 annexes), commit `f64b1b5` | Variante compacte 15 min (non conforme au 20 min officiel) |
| Atelier Web Studio | `web/index.html`, `app.js`, `data.js`, `models.js` | 6 onglets interactifs | Dépendances CDN (`bpmn-js`, Google Fonts) + chiffres 4,3 ans |
| Modèle financier Excel | *Absent* | — | **Manquant (Phase 3)** |
| Traçabilité bout-en-bout | *Absent* | — | **Manquant (Phase 4)** |
| Validation QA auto | *Absent* | — | **Manquant (Phase 7)** |

---

## 3. Matrice de conformité aux exigences du professeur

| Volet / Exigence | Prescrit par Pr. ABAKOUY | État initial | Écart / Classification |
|---|---|---|---|
| **Volet A (L1)** — Cadrage, 2 niveaux, SMART, Parties prenantes, RACI, Risques, 12 sem. | Cahier des charges p. 2–3 | Présent mais RACI sans `A` sur 1 ligne ; conflits OBJ-3/OBJ-5 | **P0** (RACI + conflits SMART) |
| **Volet B (L2)** — 5 vues obligatoires (Métier, **Fonctionnelle**, Applicative, Données, Technique) | Cahier des charges p. 3 | Vue Organisationnelle remplace silencieusement la Vue Fonctionnelle ; F04/F06 inversés | **P0** (F04/F06) / **P1** (Vue Fonctionnelle) |
| **Volet C (L2)** — Henderson & Venkatraman, 6 défis, Capacités, Maturité 5D, TIME, Dette | Cours GUSI + TD4 | Formules TIME/Capacités/Maturité exactes ; 4 scores de risque divergents (JSON vs Chap. 3) ; pont BROME 0–100 vs 1–5 implicite | **P0** (Risques APP-04/05/07/09) / **P1** (échelle BROME) |
| **Volet D (L3)** — 5 vues cibles, POS 6 zones, hiérarchie stricte 6 niveaux, ≥ 8 principes TOGAF, règles I/L/P, 3 scénarios + sensibilité | Cahier des charges p. 3–4 | 10 principes TOGAF et scénarios exacts (4,24 / 4,16) ; hiérarchie 6 niveaux POS non tabulée ; prérequis API/Cloud peu détaillés | **P1** (Hiérarchie POS + prérequis/dépendances) |
| **Volet E (L4)** — 6R, Strangler, 4 vagues, 12 lots complets, TCO/ROI/VAN/Payback, coût inaction | Cahier des charges p. 4 | Erreurs VAN (+285 vs réel), Payback (4,3 vs 4,40), 2031 OPEX (790 vs 833) ; pas de fichier Excel ; critères d'acceptation par lot incomplets | **P0** (Calculs financiers + Excel) / **P1** (Fiches lots complètes) |
| **Volet F (L4)** — ≤ 4 instances, RACI ≥ 5 décisions (1 A/ligne), 3 jalons permis, dérogations ≤ 12 mois, Data Governance | Cahier des charges p. 4 | Conforme sur le fond (RACI gouvernance 1 A/ligne) ; distinction rôles existants vs proposés à clarifier | **P2** (Distinction rôles existants / proposés) |
| **Livrable L5** — Modélisation MEGA HOPEX (BPMN, ArchiMate, CSV) | Cahier des charges p. 4–5 | Kit XML/CSV généré ; P01/P02 mêlent acteur externe dans pool interne ; statut import HOPEX non documenté | **P1** (Pools/MessageFlows BPMN + `VALIDATION_HOPEX.md`) |
| **Rapport consolidé** — 40–50 pages hors annexes | Cahier des charges p. 5 | 47 p. totales = 6 liminaires + **39 p. corps** + 2 annexes | **P1** (Monter à 42–46 p. hors annexes par contenu de fond) |
| **Soutenance (L6)** — **20 min + 10 min Q&R** | Cahier des charges p. 5 | Beamer 20 min existant (chiffres anciens) ; PPTX calibré 15 min ; pas de guide Q&R complet 4 membres | **P1** (Version officielle 20 min + dossier soutenance complet) |

---

## 4. Catalogue priorisé des constats d'audit (P0 à P3)

### P0 — Bloquants critiques de soumission

1. **[P0-01] Matrice RACI projet sans `Accountable` (`A`)**  
   *Localisation* : `livrables/L1-fiche-de-cadrage.md` (ligne 137) et `rapport/chap01_cadrage.tex` (ligne 166).  
   *Constat* : L'activité *« Réaliser l'état des lieux As-Is & modèles HOPEX (L2/L5) »* affiche `I | I | R | R | C` (zéro `A`, deux `R`).  
   *Correction* : Attribuer `A` au **COPIL** (autorité de validation collégiale du socle factuel As-Is avant passage en diagnostic) et conserver `R` pour l'Équipe d'Urbanisation et le Service IT en co-réalisation documentée, avec justification explicite de l'autorité décisionnelle.

2. **[P0-02] Erreurs mathématiques dans le dossier financier (OPEX 2031, Payback, VAN 6 %) et absence de modèle Excel reproductible**  
   *Localisation* : `rapport/chap05_sdsi.tex` (lignes 200–206), `rapport/main.tex` (ligne 191), `rapport/soutenance_L6.tex` (lignes 418–422), `web/app.js` (ligne 40), `web/index.html` (ligne 184).  
   *Constat empirique (vérifié par script)* :
   - Sur base `1 460 kMAD` croissant à `+5 %/an` exact : `2027 = 1 533,00`, `2028 = 1 609,65`, `2029 = 1 690,13`, `2030 = 1 774,64`, `2031 = 1 863,37`, `2032 = 1 956,54`.
   - En 2031, avec un OPEX cible stabilisé à `1 030 kMAD`, l'économie OPEX réelle vaut `1 863,37 - 1 030 = 833,37 kMAD` (et non `790 kMAD` indiqué sans explication).
   - Avec les flux différentiels réels (`CAPEX base = 3 790 kMAD` sur 2027–2030, économies OPEX exactes, gains de productivité 2,5 ETP = `350 kMAD/an` à partir de 2029, recettes défavorables BROME = `+203,12 kMAD/an` à partir de 2029) :
     - **Vue consolidée (économies OPEX + recettes + productivité valorisée, sur 5 ans 2027–2031)** : Gains totaux = `4 619,95 kMAD`, Cash-flow net cumulé 5 ans = `+829,95 kMAD`, **ROI 5 ans = `+21,9 %`**, **VAN(6 %) = `+421,94 kMAD`**, **Payback simple = `4,40 ans`** (et non `+20,8 %`, `+285 kMAD`, `4,3 ans`).
     - **Vue strictement budgétaire (hors valorisation ETP, donc zéro double comptage)** : Gains budgétaires 5 ans = `3 569,95 kMAD` (déficit résiduel `-220,05 kMAD` en 2031, équilibre atteint en Année 6 / 2032 avec **Payback budgétaire strict = `5,19 ans`** et **ROI 6 ans budgétaire = `+24,0 %`**).
     - **Avec réserve pour aléas de 10 % (`CAPEX = 4 169 kMAD`)** : modélisé explicitement en sensibilité (cas prudent / central / optimiste).  
   *Correction* : Construire `livrables/Modele_Financier_SDSI_AUAH.xlsx` 100 % à formules Excel vives sur horizon 2027–2032 (6 ans) avec 10 onglets, vérifier par recalcul Excel COM, et synchroniser l'ensemble des livrables.

3. **[P0-03] Inversion de qualification des flux `F04` et `F06`**  
   *Localisation* : `data/auah_gusi_data.json` (`F04 = SEMI-AUTO`, `F06 = FICHIER`) vs `rapport/chap02_existant.tex` (`F04 = Fichier`, `F06 = Semi-auto`).  
   *Constat* : Aucune source primaire (`BROME` ou `CARTO`) ne nomme ces modes techniques.  
   *Correction* : Unifier sur la qualification fonctionnellement la plus cohérente (**`F04 = FICHIER`** pour la synchronisation batch des couches SIG/PA vers E-Note ; **`F06 = SEMI-AUTO`** pour la soumission web `auah.ma` reprise manuellement dans `APP-06`), créer explicitement l'hypothèse **`H-09`** à valider par audit terrain, et synchroniser JSON, CSV, ArchiMate, rapport et web. Distinguer nettement **83,3 % (10/12)** de flux manuels/fichiers de **91,7 % (11/12)** non entièrement automatisés.

4. **[P0-04] Divergence des notes de risque sur 4 applications (`APP-04`, `APP-05`, `APP-07`, `APP-09`)**  
   *Localisation* : `data/auah_gusi_data.json` (`4, 3, 2, 2`) vs `rapport/chap03_diagnostic.tex` (`3, 4, 3, 3`).  
   *Correction* : Aligner le JSON canonique, les CSV, le web et le Chapitre 3 sur une grille argumentée unique (`APP-04 = 3`, `APP-05 = 4`, `APP-07 = 3`, `APP-09 = 3`, cohérente avec le risque juridique NR sur `APP-05`, le risque d'obsolescence image sur `APP-07` et l'absence de valeur probante sur `APP-09`).

5. **[P0-05] Contradictions sur les objectifs SMART (`OBJ-3` et `OBJ-5`)**  
   *Localisation* : `livrables/L1-fiche-de-cadrage.md` (`OBJ-3 : NR < 48h`, `OBJ-5 : Fin Année 3 / Vague 3`) vs `rapport/chap01_cadrage.tex` (`OBJ-3 : NR < 24h`, `OBJ-5 : Fin 2030 / V4`) vs `data/auah_gusi_data.json` (`L08 : <48h`, `KPI-02 : < 24h`).  
   *Correction* : Établir un registre unique d'objectifs dans `data/auah_gusi_data.json` : **`OBJ-3`** = cible opérationnelle **`< 24h` (plafond légal 48h)** à Fin 2029 (V3) ; **`OBJ-5`** = Culture Digitale **`≥ 65/100` à Fin 2030 (V4)** avec jalons intermédiaires V1 (`45/100`) et V3 (`55/100`). Propager dans L1, JSON, CSV, rapport, web et présentations.

6. **[P0-06] Absence de validation automatisée garantissant la non-dérive des livrables**  
   *Constat* : Les dérives P0-01 à P0-05 proviennent de l'absence de contrôle mécanique entre le JSON canonique, les CSV, les modèles XML, le code JS embarqué et les textes.  
   *Correction* : Implémenter `scripts/validate_project.py` (code retour non nul en cas d'erreur) + workflow `.github/workflows/validate.yml`.

### P1 — Corrections académiques importantes

7. **[P1-01] Absence de `Vue Fonctionnelle` explicite dans l'État des lieux (Volet B)**  
   *Constat* : `chap02_existant.tex` présente `Vue Organisationnelle`, `Vue Métier`, `Vue Applicative`, `Vue Données`, `Vue Technique` ; la `Vue Fonctionnelle` obligatoire est absente.  
   *Correction* : Conserver la `Vue Organisationnelle` comme cadrage institutionnel et ajouter une section dédiée **Vue Fonctionnelle As-Is** (cartographie par domaines, blocs fonctionnels et zones/îlots existants avant urbanisation, en lien direct avec la carte fonctionnelle du rapport de cartographie p. 62–65).

8. **[P1-02] Hiérarchie POS à 6 niveaux non formalisée et prérequis cibles insuffisamment explicités (Volet D)**  
   *Constat* : Le POS 6 zones est schématisé, mais la décomposition stricte **`SI → Zones → Quartiers → Îlots → Blocs applicatifs → Composants`** avec propriétaire unique par îlot n'est pas tabulée, et les dépendances externes (convention DGCT, API ANCFCC, qualification DGSSI) méritent un tableau dédié.  
   *Correction* : Ajouter la table de hiérarchie POS complète (6 niveaux + propriétaire unique par îlot) et le tableau des prérequis externes dans `chap04_architecture_cible.tex`.

9. **[P1-03] Fiches des 12 lots SDSI incomplètes par rapport aux 12 attributs exigés (Volet E)**  
   *Constat* : Les lots manquent de critères d'acceptation mesurables formalisés, de lien explicite aux `OBJ-1..5`, aux composants d'architecture et aux `KPI-01..10`.  
   *Correction* : Enrichir `data/auah_gusi_data.json`, `04_lots_projets_roadmap_SDSI.csv` et `chap05_sdsi.tex` avec tous les champs requis.

10. **[P1-04] Sémantique BPMN 2.0 perfectible (Pools externes vs Lanes internes) et absence de `docs/VALIDATION_HOPEX.md`**  
    *Constat* : `P01_Instruction_Autorisations_AsIs.bpmn` et `P02_Note_Renseignement_ToBe.bpmn` placent le demandeur / ROKHAS comme un couloir interne au Pool AUAH au lieu d'un **Participant externe (Pool séparé)** échangeant des **flux de messages (`bpmn:messageFlow`)**. De plus, aucun document ne trace formellement l'audit XML et l'état réel vis-à-vis de MEGA HOPEX.  
    *Correction* : Refactorer `scripts/generate_hopex_kit.py` pour produire des collaborations multi-pools valides avec `bpmn:messageFlow` + coordonnées BPMN-DI propres, enrichir ArchiMate 3.1 (séparation explicite As-Is / To-Be + 2 vues), et rédiger `docs/VALIDATION_HOPEX.md` marquant explicitement l'import natif HOPEX comme action manuelle restante.

11. **[P1-05] Absence de registre des sources primaires, de traçabilité bout-en-bout et de pont d'échelle BROME (0–100) vs Maturité (1–5)**  
    *Constat* : Aucune table systématique reliant les affirmations aux pages exactes des sources primaires ; aucune matrice de traçabilité `Source → Constat → Diagnostic → OBJ → Exigence → Principe → Composant → Lot → Budget → Responsable → KPI → Acceptation` ; précision manquante sur le taux de couverture exact (`1 008,05 / 40 435 = 2,49 %`, arrondi à `3 %` par BROME) et la correspondance d'échelles BROME 0–100 vs 1–5.  
    *Correction* : Créer `docs/REGISTRE_SOURCES.md`, `docs/SOURCES_MANQUANTES.md`, `data/traceability.json` et `docs/MATRICE_TRACABILITE.md`, et intégrer la synthèse dans le rapport et l'atelier web.

12. **[P1-06] Volume du corps du rapport légèrement inférieur au plancher (`39` pages vs `40–50` pages hors annexes)**  
    *Constat* : Le PDF actuel totalise 47 pages : 6 pages liminaires (garde, avant-propos, tables), **39 pages de corps** (Chapitres 1 à 6) et 2 pages d'annexes (Chapitre 7).  
    *Correction* : L'ajout strictement méthodologique (Vue Fonctionnelle As-Is, hiérarchie POS 6 niveaux, prérequis cibles, tableau 3 scénarios financiers + budgétaire vs productivité, critères d'acceptation lots, matrice de traçabilité synthétique, rôles existants vs proposés) portera naturellement le corps entre **43 et 47 pages hors annexes**.

13. **[P1-07] Durée officielle de soutenance (`20 min + 10 min Q&R`) vs deck PowerPoint `15 min`**  
    *Constat* : Le cahier des charges (`Projet_GUSI`, p. 5) fixe explicitement **20 minutes de présentation + 10 minutes de questions**. `Presentation_GUSI_AUAH_15min.pptx` suit une cible de 15 minutes.  
    *Correction* : Conserver `Presentation_GUSI_AUAH_15min.pptx` comme variante compacte explicitement étiquetée, mettre à jour le Beamer officiel 20 min (`livrables/L6_Soutenance_GUSI_AUAH.pdf`), générer la présentation PowerPoint officielle 20 min (`livrables/L6_Soutenance_GUSI_AUAH_20min.pptx`), et rédiger `docs/GUIDE_SOUTENANCE_20MIN.md` (notes orateurs 4 membres, renforcement Yassir HAMRI sur Ch. 1–2 / L1 / L2-B / BPMN P01 As-Is, script démo, plan de secours hors ligne, banque de 20 questions jury).

### P2 — Améliorations de qualité

14. **[P2-01] Distinction explicite rôles existants vs rôles cibles proposés (Volet F)**  
    Clarifier dans `chap06_gouvernance.tex` quels rôles existent déjà dans l'organigramme 2004 (Directeur, Chefs DET/DGUR/DAAF, Chef Service IT) et quels rôles sont proposés ou mutualisés (RSSI mutualisé, Correspondant CNDP/DPO, Architecte/Urbaniste réseau MATNUHPV, Data Stewards).
15. **[P2-02] Résilience hors ligne et badges épistémologiques dans l'atelier Web**  
    Remplacer les textes figés de `web/index.html` (« Rapport PDF (51 p.) », « Payback 4,3 ans »), afficher des badges explicites (`Fait vérifié`, `Déclaratif`, `Hypothèse`, `Estimation`), ajouter un onglet/volet **Traçabilité & Hypothèses**, et garantir un rendu complet 100 % hors ligne (repli vectoriel BPMN multi-pools amélioré + polices système propres).
16. **[P2-03] Cohérence des ratios et dates**  
    Mentionner systématiquement `2,49 % (arrondi à 3 % par BROME)`, la moyenne exacte des 7 axes BROME (`49,29` arrondie à `49/100`), la période historique `2019–2021` pour les données budgétaires BROME, `2026` pour la baseline estimée et `2027–2030` (extension `2031–2032` pour le payback) pour le SDSI.

### P3 — Améliorations optionnelles

17. **[P3-01] Intégration CI GitHub Actions**  
    Ajouter `.github/workflows/validate.yml` pour exécuter automatiquement `python scripts/validate_project.py` à chaque push/PR.

---

## 5. Plan de remédiation priorisé

| Ordre | Phase | Livrables produits / mis à jour | Bloquants résolus |
|---|---|---|---|
| 1 | Phases 0 & 5 | `docs/AUDIT_ACADEMIQUE.md`, `docs/REGISTRE_SOURCES.md`, `docs/SOURCES_MANQUANTES.md` | P1-05 |
| 2 | Phases 1 & 2 | `data/auah_gusi_data.json`, `livrables/L1-fiche-de-cadrage.md` | P0-01, P0-03, P0-04, P0-05 |
| 3 | Phase 3 | `scripts/generate_financial_model.py`, `livrables/Modele_Financier_SDSI_AUAH.xlsx` | P0-02 |
| 4 | Phase 4 | `data/traceability.json`, `docs/MATRICE_TRACABILITE.md` | P1-05 |
| 5 | Phase 6 | `scripts/generate_hopex_kit.py`, `hopex/*`, `docs/VALIDATION_HOPEX.md` | P1-04 |
| 6 | Phase 7 | `scripts/validate_project.py`, `docs/RAPPORT_VALIDATION_AUTO.md`, `.github/workflows/validate.yml` | P0-06, P3-01 |
| 7 | Phase 8 | `scripts/sync_web_assets.py`, `web/*` | P2-02 |
| 8 | Phase 9 | `rapport/main.tex`, `rapport/chap01..07.tex`, `rapport/Rapport_GUSI_Urbanisation_SI_AUAH.pdf` | P1-01, P1-02, P1-03, P1-06, P2-01, P2-03 |
| 9 | Phase 10 | `rapport/soutenance_L6.tex`, `livrables/L6_Soutenance_GUSI_AUAH.pdf`, `livrables/L6_Soutenance_GUSI_AUAH_20min.pptx`, `docs/GUIDE_SOUTENANCE_20MIN.md` | P1-07 |
| 10 | Phase 11 | Revue contradictoire + `docs/FINAL_READINESS_REPORT.md` + `README.md` | Clôture |
