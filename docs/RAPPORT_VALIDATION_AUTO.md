# Rapport de Validation Automatisée (`scripts/validate_project.py`)

**Résultat global** : **17 / 17 contrôles réussis** (`SUCCÈS`)

| Code | Contrôle qualité | Statut | Détail |
|---|---|---|---|
| **QA-01** | Identifiants applicatifs uniques et complets (14 apps) | **PASS** | 14 applications |
| **QA-02** | Capacités métier (10) & formule Écart = Importance - Maturité (écarts négatifs autorisés) | **PASS** | 10 capacités |
| **QA-03** | Endpoints des 12 flux valides & distribution cohérente (83,3 % manuel/fichier, 91,7 % non auto) | **PASS** | bad=[], manuel/fichier=10/12, non-auto=11/12 |
| **QA-04** | 12 lots complets, dépendances valides et graphe acyclique (DAG) | **PASS** | bad_deps=[], cycle=False, missing_fields=[] |
| **QA-05** | Matrices RACI Projet & Gouvernance : strictement 1 A et >= 1 R par ligne | **PASS** | proj_bad=[], gov_bad=[] |
| **QA-06** | Classification TIME conforme aux seuils (Valeur >= 4, Qualité >= 3) | **PASS** | erreurs=[] |
| **QA-07** | Maturité 5 dimensions & priorité = (Cible - Actuel) x Criticité | **PASS** | 5 dimensions validées |
| **QA-08** | Pondérations scénarios (= 100 %) & scores pondérés reproductibles | **PASS** | erreurs=[] |
| **QA-09** | Cohérence financière (Run 1 460, CAPEX 3 790, Vagues) & parité Excel formules vives | **PASS** | formules=375, err=0, global=TOUS CONTROLES OK, VAN5=421.95, PB=4.4 |
| **QA-10** | Références croisées Objectifs SMART <-> Lots <-> KPIs valides | **PASS** | obj=5, kpi=10 |
| **QA-11** | Traçabilité bout-en-bout complète (12 lots, 5 objectifs, 10 KPIs, 10 principes, 3 790 kMAD) | **PASS** | lots=12/12, objs=5/5, kpis=10/10, princ=10/10, budget=3790 |
| **QA-12** | Intégrité XML BPMN 2.0 (multi-pools, MessageFlows, IDs uniques, BPMN-DI) | **PASS** | erreurs=[] |
| **QA-13** | Intégrité XML ArchiMate 3.1 (IDs uniques, relations valides, 2 vues As-Is/To-Be) | **PASS** | elements=47, vues=2, rel_bad=[], node_bad=[] |
| **QA-14** | Cohérence JSON <-> 6 tables CSV MEGA HOPEX (incl. F04/F06) | **PASS** | erreurs=[] |
| **QA-15** | Parité stricte JSON canonique <-> web/data.js embarqué | **PASS** | parité exacte |
| **QA-16** | Intégrité des liens internes Markdown (README, docs/, livrables/) | **PASS** | cassés=[] |
| **QA-17** | Tests de non-régression audit (72,7 % e-services, 2,49 % vs 3 %, ROKHAS, scénario 0 rev.) | **PASS** | erreurs=[] |

Commande de reproduction : `python scripts/validate_project.py`
