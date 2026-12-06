# Urbanisation du SI & Schéma Directeur — Agences Urbaines (Cas AUAH)

Projet académique de **Gouvernance et Urbanisation des Systèmes d'Information (GUSI)** — ENSA Al Hoceima (Filière Transformation Digitale et Intelligence Artificielle — TDIA3).

- **Réalisé par** : Yassir HAMRI, Amine ESSAOUIQUI, Jalal GRINI, Amal DADDA AMAMI
- **Encadré par** : Pr. Redouan ABAKOUY

Approche à deux niveaux : **Socle commun du réseau (29 Agences Urbaines sous tutelle MATNUHPV, hors Casablanca)** + **Cas d'étude approfondi : Agence Urbaine d'Al Hoceima (AUAH)**, en continuité directe de la cartographie SI existante, avec modélisation **MEGA HOPEX**, **BPMN 2.0** et **ArchiMate 3.1**.

---

## Livrables du projet (L1 à L6)

| Livrable | Contenu | Emplacement |
|---|---|---|
| **L1** | Fiche de cadrage (Volet A) | `livrables/L1-fiche-de-cadrage.md` + Chapitre I du rapport |
| **L2–L4** | Rapport consolidé LaTeX / PDF (**47 pages**, style article de recherche Palatino, tableaux `booktabs` épurés, logos UAE/ENSAH, 13 diagrammes TikZ/PGFPlots, 26 tableaux) | `rapport/Rapport_GUSI_Urbanisation_SI_AUAH.pdf` |
| **L5** | Kit d'import **MEGA HOPEX** (2 BPMN 2.0 XML + DI, 1 ArchiMate 3.1 XML + vue 4 couches, 5 CSV UTF-8 BOM) | `hopex/` (généré par `scripts/generate_hopex_kit.py`) |
| **L6** | Support de soutenance orale Beamer PDF (**14 diapositives**, 20 min + annexe Q&R) | `livrables/L6_Soutenance_GUSI_AUAH.pdf` |
| **Atelier Web** | Visualiseur interactif (TIME/6R, Spaghetti vs Bus API, POS 6 zones, Simulateur sensibilité S1/S2/S3, Gantt, lecteur BPMN `bpmn-js` & explorateur ArchiMate) | `web/index.html` |

---

## Structure du dépôt

```text
CadastreSI/
├── AGENTS.md                        # Guide d'exploitation du dépôt
├── README.md                        # Présentation et commandes
├── data/
│   └── auah_gusi_data.json          # Source canonique unique (14 apps, 12 flux, 12 lots, TCO, RACI, KPIs)
├── docs/
│   ├── methodologie-professeur.md   # Cadres, formules et exigences Pr. ABAKOUY
│   ├── socle-factuel-auah.md        # Réconciliation factuelle BROME 2024 / Décret 2-03-221 / Cartographie
│   └── guide-mega-hopex.md          # Correspondance des vues et objets MEGA HOPEX
├── hopex/
│   ├── archimate/                   # AUAH_Urbanisation_SI_ArchiMate31.xml (44 éléments, 20 relations, 1 vue)
│   ├── bpmn/                        # P01_Instruction_Autorisations_AsIs.bpmn & P02_Note_Renseignement_ToBe.bpmn
│   └── csv/                         # 5 tables CSV d'import en masse (UTF-8 BOM, séparateur ;)
├── livrables/
│   ├── L1-fiche-de-cadrage.md       # Livrable L1 autonome
│   └── L6_Soutenance_GUSI_AUAH.pdf  # Diaporama de soutenance Beamer (L6)
├── rapport/
│   ├── main.tex                     # Rapport consolidé LaTeX (style AUAH)
│   ├── chap01_cadrage.tex .. chap07_annexes.tex
│   ├── soutenance_L6.tex            # Source LaTeX Beamer L6
│   └── Rapport_GUSI_Urbanisation_SI_AUAH.pdf
├── scripts/
│   └── generate_hopex_kit.py        # Générateur reproductible du kit MEGA HOPEX
├── tasks/
│   └── urbanisation-si-auah.md      # Journal de suivi et vérifications
└── web/
    ├── index.html                   # Atelier web interactif (ouvrable directement ou via serveur HTTP)
    ├── styles.css
    ├── app.js
    ├── data.js
    └── models.js                    # Modèles BPMN & ArchiMate embarqués pour fonctionnement hors ligne
```

---

## Commandes utiles

```powershell
# 1. Régénérer le kit MEGA HOPEX (CSV, ArchiMate 3.1 + vue, BPMN 2.0 + DI)
python scripts/generate_hopex_kit.py

# 2. Recompiler le rapport consolidé PDF (MiKTeX / TeX Live)
cd rapport
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
Copy-Item main.pdf Rapport_GUSI_Urbanisation_SI_AUAH.pdf -Force

# 3. Recompiler le support de soutenance L6 (Beamer)
pdflatex -interaction=nonstopmode soutenance_L6.tex
pdflatex -interaction=nonstopmode soutenance_L6.tex
Copy-Item soutenance_L6.pdf ../livrables/L6_Soutenance_GUSI_AUAH.pdf -Force

# 4. Lancer l'atelier web en local
python -m http.server 8080
# Puis ouvrir http://localhost:8080/web/
```

---

## Visualisation des modèles BPMN, ArchiMate et MEGA HOPEX

- **BPMN 2.0 (`.bpmn`)** : ouvrir `web/index.html` (onglet *Modèles BPMN et ArchiMate*), ou glisser-déposer sur https://demo.bpmn.io, Camunda Modeler, Bizagi Modeler, ou importer dans *MEGA HOPEX BPA*.
- **ArchiMate 3.1 (`.xml`)** : ouvrir dans **Archi** (*File → Import → Model From Open Exchange File*), ou importer dans *MEGA HOPEX EA / ITA*. Une vue graphique 4 couches pré-construite est incluse dans le fichier XML.
- **CSV MEGA HOPEX (`hopex/csv/*.csv`)** : importer via *HOPEX Excel/CSV Import Wizard* ou ouvrir dans Excel / LibreOffice Calc.
