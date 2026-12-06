# Task: Urbanisation SI & Schéma Directeur — Agences Urbaines (Cas AUAH)

## Goal
Produire les livrables complets du projet GUSI (ENSAH, TDIA3–S5, Pr. Redouan ABAKOUY) : rapport LaTeX/PDF (40–50 pages hors annexes, charte graphique et rédactionnelle alignée sur `Rapport Cartographie de SI AUAH.pdf`), visualiseur web interactif aligné sur le skill `frontend-design` avec lecteur BPMN/ArchiMate intégré, et kit d'import MEGA HOPEX (`hopex/`).

## Completed & Verified
- **Dataset canonique** : `data/auah_gusi_data.json` (14 applications, 12 flux, 10 capacités, maturité 5D, benchmark BROME 7 axes, 3 scénarios, 12 lots sur 4 vagues 2027–2030, CAPEX 3 790 kMAD, inaction 6 608 kMAD vs OPEX S2 4 480 kMAD, 6 décisions RACI à 1 seul `A`, 10 KPIs).
- **Kit MEGA HOPEX (`hopex/`)** : régénéré via `python scripts/generate_hopex_kit.py` (exit 0, tous les XML validés) :
  - `hopex/bpmn/P01_Instruction_Autorisations_AsIs.bpmn` et `P02_Note_Renseignement_ToBe.bpmn` avec coordonnées graphiques complètes `<bpmndi:BPMNDiagram>` ;
  - `hopex/archimate/AUAH_Urbanisation_SI_ArchiMate31.xml` (ArchiMate 3.1 Open Exchange : 44 éléments, 20 relations) ;
  - 5 CSV UTF-8 BOM séparateur `;` dans `hopex/csv/`.
- **Rapport LaTeX/PDF (`rapport/Rapport_GUSI_Urbanisation_SI_AUAH.pdf`)** :
  - Charte AUAH (page de garde blanche + emblème architectural TikZ, barre d'en-tête bicolore bleu `#1E6FB8` / orange `#EA7D24`, chapitres en chiffres romains bleus, sections orange `A.`/`B.`, sous-sections magenta, encadrés arrondis sarcelle `methodbox`, tableaux à en-têtes colorés) ;
  - Compilé proprement en 2 passes `pdflatex` (exit 0, **51 pages au total**, 43 pages de corps numérotées en chiffres arabes, 13 diagrammes TikZ/PGFPlots, 25 tableaux) ; vérifié visuellement par inspection PDF.
- **Atelier Web Interactif (`web/`)** :
  - Refonte complète selon le skill `frontend-design` (thème papier cadastral clair `#F6F8FA`/`#FFFFFF`, bleu `#1E6FB8`, orange `#EA7D24`, typographie `Space Grotesk` + `IBM Plex Sans` + `IBM Plex Mono`, 6 vues dont simulateur de sensibilité Coût, toggle Spaghetti/Bus, POS 6 zones et onglet **Modèles BPMN et ArchiMate** avec `bpmn-js` + repli SVG hors ligne).
  - Syntaxe vérifiée via `node --check` sur `web/data.js`, `web/models.js`, `web/app.js` (`JS_SYNTAX_OK`).

## Remaining / Unverified
- Importation effective des fichiers `hopex/` dans une instance locale de MEGA HOPEX (logiciel propriétaire non installé dans cet environnement).
- Validation terrain des hypothèses `H-01` à `H-08` auprès de la Direction, DAAF et Service IT de l'AUAH.
- Support de soutenance (L6 — diapositives) si demandé ultérieurement.
