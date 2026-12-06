# Task: Urbanisation SI & Schéma Directeur — Agences Urbaines (Cas AUAH)

## Goal
Produire les livrables complets du projet GUSI (ENSAH, Filière TDIA3, Pr. Redouan ABAKOUY ; auteurs : Yassir HAMRI, Amine ESSAOUIQUI, Jalal GRINI, Amal DADDA AMAMI) : rapport académique LaTeX/PDF (style article de recherche Palatino, tableaux `booktabs` épurés, prose humanisée), visualiseur web interactif aligné sur le skill `frontend-design` avec lecteur BPMN/ArchiMate intégré, support de soutenance Beamer L6 et kit d'import MEGA HOPEX (`hopex/`), puis publier sur `https://github.com/yassirHam/cadastre-si`.

## Completed & Verified
- **Dataset canonique** : `data/auah_gusi_data.json` (14 applications, 12 flux, 10 capacités, maturité 5D, benchmark BROME 7 axes, 3 scénarios, 12 lots sur 4 vagues 2027–2030, CAPEX 3 790 kMAD, inaction 6 608 kMAD vs OPEX S2 4 480 kMAD, 6 décisions RACI à 1 seul `A`, 10 KPIs).
- **Kit MEGA HOPEX (`hopex/`)** : généré via `python scripts/generate_hopex_kit.py` (exit 0, tous les XML validés) :
  - `hopex/bpmn/P01_Instruction_Autorisations_AsIs.bpmn` et `P02_Note_Renseignement_ToBe.bpmn` avec coordonnées graphiques complètes `<bpmndi:BPMNDiagram>` ;
  - `hopex/archimate/AUAH_Urbanisation_SI_ArchiMate31.xml` (ArchiMate 3.1 Open Exchange : 44 éléments, 20 relations + vue graphique 4 couches) ;
  - 5 CSV UTF-8 BOM séparateur `;` dans `hopex/csv/`.
- **Rapport LaTeX/PDF (`rapport/Rapport_GUSI_Urbanisation_SI_AUAH.pdf`)** :
  - Style article/monographie de recherche en Palatino (`mathpazo`), logos officiels UAE et ENSAH (`rapport/assets/logo_uae.png`, `logo_ensah.png`), 4 auteurs, sans mention de semestre ;
  - Tableaux académiques `booktabs` purs (zéro fond coloré, zéro zébrage, zéro boîte `tcolorbox` grisée, notes unboxed avec filets horizontaux fins) ;
  - Prose française humanisée sur les 7 chapitres (zéro cadrage par contraste, zéro tiret cadratin `---`, zéro métaphore de remplissage) ;
  - Compilé proprement en 2 passes `pdflatex` (exit 0, 13 diagrammes TikZ/PGFPlots, 26 tableaux) et vérifié visuellement par inspection PDF.
- **Support de soutenance L6 (`livrables/L6_Soutenance_GUSI_AUAH.pdf`)** :
  - 14 diapositives Beamer (palette sobre Oxford Navy, logos UAE/ENSAH, 4 auteurs, sans mention de semestre), compilé proprement (`pdflatex` exit 0).
- **Atelier Web Interactif (`web/`)** :
  - Refonte selon le skill `frontend-design` (6 vues, simulateur de sensibilité Coût, toggle Spaghetti/Bus, POS 6 zones, lecteur `bpmn-js` + explorateur ArchiMate avec repli SVG hors ligne). Syntaxe JS vérifiée via `node --check`.
- **Dépôt GitHub (`https://github.com/yassirHam/cadastre-si`)** :
  - `.gitignore` exclut les 9 PDFs sources/ressources et les fichiers temporaires LaTeX.

## Remaining / Unverified
- Importation effective des fichiers `hopex/` dans une instance locale de MEGA HOPEX (logiciel propriétaire non installé dans cet environnement).
- Validation terrain des hypothèses `H-01` à `H-08` auprès de la Direction, DAAF et Service IT de l'AUAH.
