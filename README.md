# Urbanisation du SI & Schéma Directeur — Agences Urbaines (Cas AUAH)

Projet académique de **Gouvernance et Urbanisation des Systèmes d'Information (GUSI)** — ENSA Al Hoceima (Filière Transformation Digitale et Intelligence Artificielle — TDIA3).

- **Réalisé par** : Yassir HAMRI, Amine ESSAOUIQUI, Jalal GRINI, Amal DADDA AMAMI
- **Encadré par** : Pr. Redouan ABAKOUY
- **Périmètre à deux niveaux** : Socle commun du réseau des **29 Agences Urbaines sous tutelle MATNUHPV** (hors Casablanca) + Étude de cas approfondie de l'**Agence Urbaine d'Al Hoceima (AUAH)**, horizon **2027–2030** (extension financière 2031–2032).

---

## Index complet des livrables

| Catégorie | Livrable / Description | Fichier |
|---|---|---|
| **L1 (Volet A)** | Fiche de cadrage autonome (SMART unifiés, RACI 1 seul A/ligne, 8 risques, 12 semaines) | [`livrables/L1-fiche-de-cadrage.md`](livrables/L1-fiche-de-cadrage.md) |
| **L2–L4 (Rapport)** | Rapport consolidé LaTeX / PDF (**52 p. totales : 42 p. corps hors annexes**, police Latin Modern, `booktabs` pur, logos UAE/ENSAH, 5 vues obligatoires, POS 6 niveaux, traçabilité) | [`rapport/Rapport_GUSI_Urbanisation_SI_AUAH.pdf`](rapport/Rapport_GUSI_Urbanisation_SI_AUAH.pdf) |
| **Modèle Financier** | Classeur Excel reproductible (**10 onglets, 369+ formules vives, 0 erreur**, cas Prudent/Central/Optimiste + vue cash strict + **scénarios sans recettes défavorables**) | [`livrables/Modele_Financier_SDSI_AUAH.xlsx`](livrables/Modele_Financier_SDSI_AUAH.xlsx) |
| **L5 (MEGA HOPEX)** | Kit d'import standardisé : 2 BPMN 2.0 multi-pools + MessageFlows, 1 ArchiMate 3.1 (47 éléments, 44 relations, 2 vues As-Is/To-Be), 6 CSV UTF-8 BOM (import natif HOPEX en attente d'instance logicielle) | [`hopex/`](hopex/) & [`docs/VALIDATION_HOPEX.md`](docs/VALIDATION_HOPEX.md) |
| **L6 (Soutenance 20 min)** | Support officiel **20 min + 10 min Q&R** (Beamer PDF + PowerPoint 20 min synchronisé + Guide orateurs / démo / 20 Q&R) | [`livrables/L6_Soutenance_GUSI_AUAH.pdf`](livrables/L6_Soutenance_GUSI_AUAH.pdf), [`livrables/L6_Soutenance_GUSI_AUAH_20min.pptx`](livrables/L6_Soutenance_GUSI_AUAH_20min.pptx), [`docs/GUIDE_SOUTENANCE_20MIN.md`](docs/GUIDE_SOUTENANCE_20MIN.md) |
| **Atelier Web** | Démonstrateur décisionnel 7 onglets (TIME/6R, Spaghetti vs Bus API, POS, sensibilité S1–S3, Traçabilité & Hypothèses, lecteur BPMN hors ligne) | [`web/index.html`](web/index.html) |
| **Traçabilité & Audit** | Registre canonique, traçabilité bout-en-bout, sources vérifiées, sources manquantes, registre final des corrections | [`data/auah_gusi_data.json`](data/auah_gusi_data.json), [`data/traceability.json`](data/traceability.json), [`docs/MATRICE_TRACABILITE.md`](docs/MATRICE_TRACABILITE.md), [`docs/REGISTRE_SOURCES.md`](docs/REGISTRE_SOURCES.md), [`docs/SOURCES_MANQUANTES.md`](docs/SOURCES_MANQUANTES.md), [`docs/AUDIT_ACADEMIQUE.md`](docs/AUDIT_ACADEMIQUE.md), [`docs/FINAL_READINESS_REPORT.md`](docs/FINAL_READINESS_REPORT.md), [`docs/FINAL_CORRECTION_REGISTER.md`](docs/FINAL_CORRECTION_REGISTER.md) |
| **QA Automatisée** | Suite de 17 contrôles bloquants (`exit code 0` requis, incluant tests de non-régression audit) + workflow GitHub Actions | [`scripts/validate_project.py`](scripts/validate_project.py), [`docs/RAPPORT_VALIDATION_AUTO.md`](docs/RAPPORT_VALIDATION_AUTO.md), [`.github/workflows/validate.yml`](.github/workflows/validate.yml) |

---

## Commandes de reproduction complète

```powershell
# 1. Régénérer le modèle financier Excel (351 formules vives)
python scripts/generate_financial_model.py

# 2. Régénérer le kit MEGA HOPEX (6 CSV, ArchiMate 3.1 2 vues, BPMN 2.0 multi-pools)
python scripts/generate_hopex_kit.py

# 3. Synchroniser les données embarquées de l'atelier web (web/data.js et web/models.js)
python scripts/sync_web_assets.py

# 4. Exécuter la suite de validation QA automatisée (16 contrôles)
python scripts/validate_project.py

# 5. Recompiler le rapport consolidé PDF (MiKTeX / TeX Live, 2 passes)
Push-Location rapport
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
Copy-Item main.pdf Rapport_GUSI_Urbanisation_SI_AUAH.pdf -Force

# 6. Recompiler le diaporama officiel L6 (Beamer 20 min)
pdflatex -interaction=nonstopmode soutenance_L6.tex
pdflatex -interaction=nonstopmode soutenance_L6.tex
Copy-Item soutenance_L6.pdf ../livrables/L6_Soutenance_GUSI_AUAH.pdf -Force
Pop-Location

# 7. Ouvrir l'atelier web (fonctionne aussi directement hors ligne en double-clic sur web/index.html)
python -m http.server 8080
# URL locale : http://localhost:8080/web/
```
