# Préparation de soutenance — Yassir HAMRI

> **Périmètre :** Chapitres 1 et 2, livrables L1 et L2-B, processus BPMN P01 As-Is. Cette attribution vient de `separation.txt` fourni avec le projet ; elle ne constitue pas une responsabilité officielle vérifiable dans le code GitHub.  
> **Base documentaire :** rapport GUSI 47 pages (`rapport/Rapport_GUSI_Urbanisation_SI_AUAH.pdf`), `livrables/L1-fiche-de-cadrage.md`, `docs/socle-factuel-auah.md`, `docs/methodologie-professeur.md`, `data/auah_gusi_data.json`, `hopex/bpmn/P01_Instruction_Autorisations_AsIs.bpmn`, `web/`.  
> **Fiabilité :** « rapport/BROME » = donnée rapportée ou attribuée au diagnostic 2024, pas audit terrain personnel ; « estimation » = hypothèse de travail ; « cible » = projet non déployé. Le rapport BROME original et le rapport de cartographie antérieur ne sont pas inclus dans ce dépôt : éviter d'affirmer leur vérification indépendante.  
> **Attention :** le PDF emploie la numérotation de chapitre 1–15 pour la partie de Yassir, correspondant aux pages physiques 7–21 du PDF.

## 1. Ce que tu dois démontrer

Tu dois être capable de répondre à quatre questions : **Pourquoi urbaniser ? Quel périmètre étudier ? Comment le SI existant fonctionne-t-il réellement ? Sur quelles preuves ou hypothèses repose le diagnostic ?**

Ta responsabilité n'est **pas** de présenter la totalité de l'architecture cible, mais tu dois pouvoir relier l'As-Is au diagnostic, à la cible et au SDSI des autres membres. La démonstration interactive porte sur **P01 — Instruction des autorisations As-Is**, pas sur P02 (NR To-Be, attribué à Jalal).

## 2. Discours oral structuré — version ~5 minutes (à adapter à la durée effective)

### 0:00–0:45 — Mission et problématique

« Notre projet porte sur l'urbanisation du système d'information des Agences Urbaines marocaines, avec un cas d'étude détaillé, l'Agence Urbaine d'Al Hoceima. Les agences ont des missions de planification urbaine, d'instruction des autorisations et de service aux citoyens. Or, la dématérialisation d'un dépôt ne suffit pas si le traitement derrière exige encore l'impression, la ressaisie et des échanges de fichiers. Notre question de départ est donc : comment passer d'un SI fragmenté à un SI cohérent, gouverné et interopérable, sans interrompre les missions publiques ? »

### 0:45–1:30 — Pourquoi deux niveaux et pourquoi Al Hoceima ?

« Nous travaillons à deux échelles. La première est le réseau des 29 agences sous tutelle MATNUHPV, afin d'identifier ce qui peut être mutualisé. La deuxième est l'AUAH, pour étudier un cas concret avec ses processus, applications, données et contraintes. Le diagnostic BROME 2024 cité dans notre rapport indique 50 collaborateurs, un budget moyen de 40,44 MDH pour 2019–2021, environ 1,01 MDH de recettes propres et un taux de couverture de 3 %. L'AUAH présente également une contrainte territoriale forte : le risque sismique et la CAUA. Son score de maturité digitale est de 49/100, avec une culture digitale à 29/100 contre un leadership à 74/100. C'est le contraste entre ambition et capacités opérationnelles qui rend l'étude pertinente. »

### 1:30–2:15 — Cadrage, objectifs, méthode

« Le périmètre exclut Casablanca, dont la tutelle diffère, et exclut le développement effectif des logiciels cibles. Nous produisons une étude d'architecture et un schéma directeur. Cinq objectifs SMART structurent le projet : interopérabilité et arrêt des ressaisies, référentiel foncier vectoriel unique, e-services complets, cybersécurité/conformité et gouvernance avec acculturation. La démarche de réalisation est cadrée sur douze semaines, distincte du déploiement du SDSI en quatre vagues entre 2027 et 2030. Nous avons identifié les acteurs : tutelle, Direction, DET, DGUR, DAAF, Service Informatique, DGCT, ANCFCC, régulateurs et usagers. »

### 2:15–3:15 — Cartographie As-Is en cinq vues

« Nous avons étudié cinq vues : organisationnelle, métier/processus, applicative, données et technique. Dans l'organisation, le DET porte notamment les études, la topographie et la BDU ; la DGUR instruit les autorisations ; la DAAF gère les moyens de support ; le Service Informatique dépend de la Direction et il n'existe pas de division DSI dédiée dans l'organigramme examiné. Pour l'applicatif, notre portefeuille de travail couvre 14 applications et ensembles, pour 1 460 kMAD par an de fonctionnement **estimé**. Pour les données, les cinq MCD historiques restent cloisonnés, sans identifiant parcellaire maître commun. Pour la technique, les serveurs locaux et l'absence de PRA distant constituent une vulnérabilité particulièrement importante en zone sismique. »

### 3:15–4:20 — Démonstration BPMN P01

« Voici le processus P01 d'instruction des autorisations, modélisé en BPMN 2.0. Un architecte dépose un dossier sur ROKHAS. Le Bureau de Suivi reçoit le dossier, imprime et paraphe la fiche, puis ressaisit les métadonnées dans le SI interne. La DGUR et le DET vérifient ensuite la parcelle, le Plan d'Aménagement et la contrainte CAUA au moyen du SIG. La commission aboutit à une décision favorable ou défavorable ; la décision finale est notifiée sur ROKHAS. **Le point clé est la rupture entre ROKHAS et le SI local** : le dépôt est numérique, mais le processus global ne l'est pas. Cette rupture introduit erreurs, délais et difficultés de traçabilité. »

### 4:20–5:00 — Chiffres, rigueur et transition

« Nos douze flux recensés comprennent six échanges manuels, quatre par fichiers, un semi-automatique et un automatique : dix sur douze, soit environ 83 %, sont manuels ou par fichiers, et onze sur douze ne sont pas entièrement automatiques. Ces flux sont une cartographie de travail à confirmer. Nous séparons donc les constats documentaires des hypothèses nécessitant un audit sur site, notamment les coûts détaillés, la nature des logiciels internes et la réalité de certaines briques annoncées dans l'ancien rapport. Ce diagnostic fournit à la suite de l'équipe les problèmes à classer et les écarts à traiter dans l'architecture cible. »

## 3. Les notions à savoir expliquer sans notes

| Concept | Explication exacte | Exemple AUAH |
|---|---|---|
| Cartographie SI | Description structurée de l'existant : acteurs, processus, applications, données, infrastructure et flux. | Les 5 vues As-Is et P01. |
| Urbanisation SI | Organisation et évolution maîtrisée du SI selon des principes, zones, interfaces et trajectoires. | Passer des échanges artisanaux à une architecture modulaire. |
| Gouvernance SI | Droits de décision, responsabilités, arbitrages, contrôle et suivi des changements. | Sponsor, COPIL, RACI, comité d'architecture cible. |
| As-Is / To-Be | État actuel documenté / état cible proposé, à ne jamais confondre. | P01 As-Is ; P02 Note de renseignement To-Be. |
| BPMN 2.0 | Notation de processus : événements, tâches, passerelles, flux, couloirs et participants. | Dépôt → impression → ressaisie → vérification → décision. |
| RACI | Responsible (réalise), Accountable (rend compte/décide), Consulted, Informed. | L1 : Sponsor A, équipe urbanisation R. |
| SMART | Spécifique, Mesurable, Atteignable, Réaliste/Pertinent, Temporellement défini. | Zéro ressaisie ROKHAS visée fin 2028. |
| SIG | Système d'information géographique : gestion/analyse de données spatiales. | ArcGIS et PostGIS. |
| BDU | Banque de Données Urbaines contenant géométries, zonages et informations urbaines. | Parcelles, PA, CAUA. |
| MCD | Modèle conceptuel de données : entités, attributs, relations, indépendamment du logiciel. | Dossiers, études urbaines, foncier, infractions, GED/courrier. |
| CAUA | Carte d'Aptitude à l'Urbanisation ; contraintes géotechniques/sismiques du territoire. | Vérification d'aptitude d'une parcelle. |
| ROKHAS / DGCT | Plateforme nationale d'instruction et organisme qui en assure le pilotage dans le rapport. | Dépôt numérique, mais double saisie interne dans l'As-Is étudié. |
| ANCFCC | Agence Nationale de la Conservation Foncière, du Cadastre et de la Cartographie. | Données cadastrales nécessaires à la BDU. |
| Shadow IT | Outils non gouvernés ou parallèles au SI de référence. | Registres et statistiques Excel/papier. |
| API | Contrat informatique d'échange entre systèmes. | Connecteur ROKHAS ↔ SI métier envisagé, sous réserve d'accord. |
| PRA | Plan de Reprise d'Activité, restauration après incident majeur. | Site distant hors zone sismique recommandé. |
| CAPEX / OPEX | Investissements / dépenses d'exploitation récurrentes. | 3 790 kMAD de CAPEX cible contre 1 460 kMAD/an OPEX As-Is estimé. |
| kMAD / MDH | Milliers de dirhams / millions de dirhams. | 1 460 kMAD = 1,46 MDH. |

## 4. Le cadrage — questions de jury et réponses argumentées

**Q01 — Pourquoi la cartographie ne suffit-elle pas ?** Elle décrit les dépendances actuelles ; elle ne choisit ni les priorités d'investissement, ni la cible, ni les responsabilités de transformation. L'urbanisation se sert de cette description pour faire évoluer le SI.

**Q02 — Pourquoi 29 agences ?** Le rapport délimite le réseau sous tutelle MATNUHPV, sans l'Agence Urbaine de Casablanca, distincte institutionnellement. Ce périmètre autorise une comparaison et la recherche de composants mutualisables. Ne pas généraliser les chiffres AUAH aux 29 agences.

**Q03 — Pourquoi avoir retenu l'AUAH ?** Cas concret, organigramme disponible, ancien travail de cartographie, faibles recettes propres (3 % de couverture), exposition sismique, maturité numérique contrastée. Ce choix n'implique pas un audit de production réalisé.

**Q04 — Quelles missions des Agences Urbaines ?** Planification/études (SDAU, PA, PDAR), instruction d'autorisations, note de renseignement et assistance/suivi territorial ; le contrôle des chantiers doit être distingué à la lumière de la loi 66-12.

**Q05 — Quelle différence entre le budget 40,44 MDH et le coût SI 1,46 MDH ?** 40,44 MDH est un budget total moyen historique d'agence sur 2019–2021 ; 1,46 MDH/an est une estimation du fonctionnement du portefeuille SI de notre modèle. Ce ne sont pas la même année, la même assiette ni le même degré de fiabilité.

**Q06 — Comment justifier les 3 % ?** Le rapport attribue 1,008 MDH de recettes propres pour 40,435 MDH de budget moyen ; 1,008 / 40,435 ≈ 2,49 %, présenté comme 3 % après arrondi. Parler du « taux de couverture déclaré/arrondi du diagnostic » et non de capacité d'autofinancement exacte.

**Q07 — Qu'est-ce qu'un objectif SMART ?** Une cible explicite, mesurable et datée, par exemple fin 2028, zéro ressaisie manuelle pour les flux critiques ROKHAS, **sous réserve de l'obtention d'une interface et de conventions d'échange**.

**Q08 — Quelles exclusions ?** Casablanca, développement effectif des applications, réforme générale du personnel. Le projet produit des modèles et un plan, non une installation cloud prouvée.

**Q09 — Pourquoi une contrainte d'exploitation locale ?** 50 employés au total et absence de division DSI dans l'organigramme ; une architecture demandant une grande équipe IT permanente serait disproportionnée. Le nombre exact de techniciens doit être vérifié.

**Q10 — Pourquoi l'approche par vagues ?** Limiter interruptions de service, risques de migration, contraintes humaines et budgétaires ; respecter les dépendances techniques. Distinguer 12 semaines de démarche académique de 2027–2030 pour le plan d'évolution.

**Q11 — Quel est le rôle du sponsor ?** Porter le projet, arbitrer, approuver les décisions structurantes et garantir l'alignement stratégique. Dans la RACI de projet, le directeur est A pour le cadrage et le SDSI, le COPIL A pour le diagnostic et la cible.

**Q12 — Que veut dire A/R ?** A : accountable, détenteur de l'autorité finale et responsable du résultat ; R : responsable de l'exécution. Une bonne RACI comporte normalement **un seul A par décision** ; la ligne « réaliser l'As-Is » du L1 et du rapport ne contient aucun A : faiblesse à signaler, pas à dissimuler.

**Q13 — Pourquoi ces parties prenantes ?** Le Directeur/MATNUHPV ont pouvoir d'arbitrage ; DET/DGUR sont propriétaires opérationnels ; DGCT/ANCFCC détiennent les interfaces externes ; CNDP/DGSSI cadrent conformité/sécurité ; usagers bénéficient des services. La matrice intérêt–influence adapte l'effort de gestion.

**Q14 — Quelles lois jouent un rôle ?** 09-08 pour la protection des données, 05-20 pour la cybersécurité, 43-20 pour les services de confiance électroniques, 55-19 pour la simplification, 66-12 pour le contrôle/infractions et 12-90 / 25-90 pour les activités d'urbanisme. Le détail des obligations applicables doit être contrôlé à la source juridique ; ne pas affirmer qu'une simple technologie « garantit la conformité ».

**Q15 — Quels risques de cadrage sont décisifs ?** Fiabilité déclarative des données, résistance culturelle (29/100), ressources IT limitées, impossibilité d'obtenir une API ROKHAS/ANCFCC, financement faible, évolutivité du référentiel HOPEX, conformité tardive et dérive de périmètre. Donner pour chacun un responsable, une mesure et une vérification.

## 5. L'état des lieux — questions de jury avancées

**Q16 — Quelles sont les cinq vues ?** Organisationnelle (qui), métier/processus (quoi/comment), applicative (outils), données (information/référentiels) et technique (hébergement/infrastructure). Le dossier parle parfois des vues « métier, fonctionnelle, applicative, données, technique » : les deux découpages ne sont **pas strictement identiques** ; la vue organisationnelle explicite existe au chapitre 2.

**Q17 — DET, DGUR, DAAF, Informatique : qui fait quoi ?** DET : études, urbanisme, topographie, foncier/BDU et NR ; DGUR : instruction, juridique et suivi des infractions ; DAAF : budget, marchés, RH, courrier/archives ; IT : maintenance SI, équipements et support.

**Q18 — Quels sont les processus recensés ?** Réseau : 14 processus normalisés BROME, regroupés en pilotage, métier et support. Ancien rapport AUAH : 19 processus métiers/techniques. Cette étude : 10 **capacités** métier ; ces trois nombres décrivent des unités différentes et ne sont pas contradictoires.

**Q19 — Quelle capacité est la plus en retard ?** CAP-10 sécurité/conformité/continuité : importance 5, maturité 1, écart +4. CAP-02 foncier, CAP-03 instruction, CAP-06 relation usagers et CAP-08 veille ont +3. La notation est une évaluation du dossier, pas un sondage vérifié sur place.

**Q20 — Pourquoi 14 applications ?** Inventaire consolidé APP-01 à APP-14 couvrant plateformes nationales, SIG, DAO, portail/E-Note, SI métier, supports, messagerie et registres. Il mélange **applications, ensembles applicatifs et pratiques de Shadow IT**, pas 14 logiciels strictement comparables.

**Q21 — Quelle est la ventilation du portefeuille ?** APP-01 ROKHAS 0, APP-02 ArcGIS/PostGIS 320, APP-03 AutoCAD 110, APP-04 portail 140, APP-05 E-Note 90, APP-06 SI métier 260, APP-07 TAAMIR 0, APP-08 CHIKAYA 0, APP-09 GEC 85, APP-10 archives 70, APP-11 finances 180, APP-12 RH/paie 95, APP-13 messagerie 65, APP-14 Excel/papier 45 kMAD/an. **Total 1 460 kMAD/an estimés, pas une facture contractuelle vérifiée.**

**Q22 — Quels sont les cinq MCD ?** Dossiers d'instruction, Études urbaines, Études foncières, Infractions, GED/Courrier. Les cinq familles de données sont connues par le dossier ; leurs schémas complets ne sont pas présents dans le dépôt et ne doivent pas être inventés.

**Q23 — Qu'est-ce que la clé parcellaire unique ?** Un identifiant maître reliant parcelles, dossiers, autorisations, documents et données spatiales. Le `ID_Parcelle_BDU` est proposé dans la cible : **il n'existe pas comme clé maîtresse vérifiée dans l'As-Is**.

**Q24 — Pourquoi Lambert Maroc ?** Référentiel de coordonnées utilisé pour les couches spatiales du projet. Une géométrie SIG sans projection maîtrisée provoque des superpositions/mesures erronées. Le code EPSG exact varie selon la zone ; ne pas annoncer un EPSG unique sans métadonnées terrain.

**Q25 — Raster et vecteur ?** Raster = grille de pixels, adaptée à visualiser un plan image ; vecteur = objets géométriques avec attributs, utiles aux calculs d'intersection, aux requêtes par parcelle et au contrôle topologique. TAAMIR en Raster ne remplace pas une BDU parcellaire vecteur.

**Q26 — Quels sont les flux à problème ?** F01 ROKHAS → SI métier (ressaisie), F02 ROKHAS → ArcGIS (manual), F03 AutoCAD → BDU (fichier/conversion), F07 BDU → TAAMIR (export Raster), F08 CHIKAYA → registre, F09 métier → compta, F10 stats → Excel, F11 GEC → archives. Voir l'écart F04/F06 au registre ci-dessous.

**Q27 — Que signifient 83 % ?** Dans le modèle, six flux sont manuels et quatre passent par fichiers : **(6 + 4) / 12 = 83,3 %**. Le modèle compte également un flux semi-automatique et un flux automatique. Si l'on considère tous les flux *non entièrement automatisés*, c'est 11/12 = 91,7 %. Bien distinguer les définitions.

**Q28 — Et le chiffre 2,5 ETP ?** C'est une estimation citée par le rapport des pertes liées aux ressaisies, pas un chronométrage réalisé par nous. ETP = équivalent temps plein ; l'estimation devrait être validée en mesurant dossiers/an × minutes de ressaisie × coût horaire.

**Q29 — Pourquoi l'absence de PRA est critique ?** Les services/archives locaux peuvent être indisponibles en cas de sinistre matériel, cyber ou sismique ; la reprise exige redondance, sauvegardes, tests et procédures. L'hébergement cloud seul n'est pas un PRA.

**Q30 — Peut-on affirmer que l'AUAH utilise déjà WSO2 et Keycloak ?** Non. Le dossier classe explicitement cette affirmation en hypothèse H-02 à auditer : l'ancien rapport étudiant confond probablement une représentation cible et l'existant réellement déployé.

**Q31 — Pourquoi les données BROME 2024 décrivent-elles 2026 ?** H-01 réutilise les observations historiques comme **baseline de travail**, faute d'audit actualisé. Ce n'est pas une mesure directe de la situation de décembre 2026.

**Q32 — Que démontre le BPMN ?** La séquence opératoire et les passages de relais, surtout l'absence d'interface automatisée entre le dépôt ROKHAS et l'instruction interne. Il ne démontre pas qu'une API existe, ni les performances réelles.

**Q33 — Que signifie un losange avec X ?** Passerelle exclusive BPMN : selon l'avis, le flux emprunte la branche favorable OU défavorable. La sortie finale est la notification.

**Q34 — Le modèle P01 est-il directement exécutable ?** Non : `isExecutable="false"`. C'est une modélisation BPMN de communication/analyse, non un workflow opérationnel connecté à ROKHAS.

**Q35 — Qu'est-ce qu'il manque pour une automatisation ?** Accords et contrats API DGCT, identifiants de dossiers/parcelles, droits d'accès, modèle de données, gestion d'erreurs et d'événements, audit/sécurité, procédures de reprise, validation juridique et recette métier.

## 6. Démonstration technique P01 — parcours exact

1. Lancer depuis la racine : `python -m http.server 8080`, puis ouvrir `http://localhost:8080/web/`. Il faut démarrer à la **racine**, pas à l'intérieur de `web/`, pour conserver les chemins de téléchargement `../hopex/`.
2. Ouvrir l'onglet **Modèles BPMN et ArchiMate** puis **P01 Instruction As-Is (Rupture ROKHAS)**.
3. Montrer les trois couloirs : **Demandeur/Architecte (ROKHAS)**, **Bureau de Suivi**, **Instruction & SIG (DGUR/DET)**.
4. Lire le diagramme de gauche à droite : `Start_Depot` → `Task_ImpParaphe` → `Task_Ressaisie` → `Task_VerifSIG` → `Gw_Avis` → `Task_AvisFav` / `Task_AvisDefav` → `End_Notif`.
5. Montrer précisément les deux étapes manuelles : **impression/paraphe** et **ressaisie**. Les relier aux flux `F01` et `F02` dans l'onglet **POS cible et flux**.
6. Expliquer que l'atelier n'est **pas** le SI de production de l'AUAH : c'est un visualiseur académique HTML/JavaScript de fichiers BPMN/ArchiMate.
7. Si le moteur CDN `bpmn-js` n'est pas chargé, l'application prévoit un dessin SVG de secours. Le XML source complet se télécharge dans `hopex/bpmn/`.
8. Enchaîner sur le diagnostic de l'équipe : le P01 sert à justifier la priorité d'interopérabilité et de gouvernance des données.

**Architecture du dépôt pour la démo :** `data/auah_gusi_data.json` = source canonique ; `web/data.js` = données embarquées ; `web/models.js` = modèles BPMN/ArchiMate embarqués ; `web/app.js` = rendu, onglets, visuels et événements ; `web/index.html` = interface ; `scripts/generate_hopex_kit.py` = génération des modèles HOPEX/CSV. L'atelier est un outil de démonstration, **pas** une intégration réelle avec ROKHAS.

## 7. Questions transversales : préparer les relances du jury

**TIME vs 6R ?** TIME classe le portefeuille selon valeur métier et qualité technique ; 6R définit l'action de migration propre à une application.

**Pourquoi S2 hybride ?** Mutualisation d'une infrastructure et des briques transverses, maintien de paramètres locaux (CAUA) et adaptation à la contrainte financière. Scores du rapport : S2 4,24/5 contre S1 2,45 et S3 2,80 ; ces notes sont des choix de pondération argumentés, pas des mesures physiques.

**Pourquoi 3,79 MDH et ROI 20,8 % ?** Douze lots échelonnés 2027–2030. Calcul annoncé : (4 577 − 3 790)/3 790 ≈ 20,8 %. Il dépend d'hypothèses et ne prouve pas une rentabilité constatée ; voir les réserves sur la VAN et la chronologie des gains ci-dessous.

**Quels comités de gouvernance ?** COSI stratégie, comité d'architecture, COPROJ projets, cellule sécurité/conformité. Le COPIL du **projet d'étude** n'est pas nécessairement le même comité que le COSI du **SDSI cible**.

**Qu'est-ce que MEGA HOPEX ?** Un référentiel d'architecture/gestion des processus. Ici le dépôt livre des fichiers au format BPMN 2.0 XML avec coordonnées DI, un modèle ArchiMate et des CSV ; leur import réel dans HOPEX n'a **pas** été vérifié.

## 8. Registre de divergences et de points à vérifier **avant la soutenance**

| Priorité | Observation vérifiée dans les fichiers | Ce qu'il faut dire / faire |
|---|---|---|
| **P0** | **F04 et F06** : Tableau 2.3 du PDF : F04 = `Fichier`, F06 = `Semi-au.` ; `data/auah_gusi_data.json` : F04 = `SEMI-AUTO`, F06 = `FICHIER`. Les totaux 6/4/1/1 restent corrects mais l'attribution précise diffère. | Ne pas affirmer la classe de ces deux flux comme certaine ; corriger ensemble PDF, JSON, CSV, JS après audit métier ou décision explicite sur la source. |
| **P0** | `livrables/L1-fiche-de-cadrage.md` et tableau 1.3 du rapport : la ligne **Réaliser l'état des lieux As-Is** comporte deux R et **aucun A**, malgré le titre « strictement un seul A par ligne ». | Proposer de désigner un Accountable (probablement COPIL/Sponsor, à arbitrer), puis harmoniser toutes les versions. |
| **P1** | Le chapitre 2 décrit les flux comme **83 % manuels ou fichiers**, mais les risques techniques peuvent être présentés plus rigoureusement comme **11/12 non entièrement automatiques (91,7 %)**. | Définir le dénominateur avant d'annoncer le pourcentage ; le « 83 % » reste exact sous sa définition propre. |
| **P1** | Le L1 donne OBJ-5 « fin Année 3 / Vague 3 », le tableau 1.1 du rapport donne **fin 2030/V4**. Le L1 décrit OBJ-3 comme « NR <48 h », le rapport cible « NR <24 h ». | En soutenance, annoncer explicitement les cibles de la version consolidée : OBJ-3 <24 h fin 2029, OBJ-5 fin 2030 ; harmoniser le L1 lors d'une révision éditoriale. |
| **P1** | Le PDF revendique le **ROI 20,8 %**, la VAN **+285 kMAD** et le payback **4,3 ans** : le modèle financier n'expose pas un échéancier rigoureux de flux nets justifiant indépendamment VAN et payback. | Répondre que ROI est vérifiable arithmétiquement, mais VAN/payback restent **à reproduire**, année par année et sans double compte, avant toute affirmation de validation financière. |
| **P1** | Les sources primaires BROME 2024, organigramme officiel et ancien rapport de cartographie sont cités dans `docs/` mais **non présents dans le dépôt**, qui contient des synthèses secondaires. | Utiliser « selon BROME, tel que cité dans notre dossier » ; prévoir pages originales ou annexes source si le jury demande preuve directe. |
| **P1** | Le dernier commit inclut `Presentation_GUSI_AUAH_15min.pptx`, tandis que `README.md` annonce une présentation Beamer de 20 minutes, et `separation.txt` anticipe 5 minutes chacun (20 minutes total). | Confirmer **la présentation effectivement utilisée** et le temps accordé : 15 minutes/4 personnes ne permettent pas mécaniquement 5 minutes par personne. |
| **P2** | Le PDF parle de « 5 vues » au sens organisationnelle, métier, applicative, données, technique, tandis que la méthodologie demande métier, fonctionnelle, applicative, données, technique. | Expliquer les deux découpages sans prétendre qu'ils sont identiques ; produire une correspondance de vues si nécessaire. |
| **P2** | La table 2.2 attribue `Avéré` à certains composants mais l'annexe H-02 indique que leurs versions avancées/déploiements ne sont pas audités. Plusieurs coûts d'applications support sont H-06–H-08 ; tout le coût annuel est estimé H-05. | Distinguer « famille fonctionnelle attestée » de « produit, version, licence et mode d'exploitation vérifiés ». |
| **P2** | Le scénario cible utilise parfois la formule « Cloud souverain qualifié DGSSI », qui ne prouve ni la qualification d'un prestataire choisi ni la conformité globale aux lois. | Formuler comme exigence d'architecture cible et preuve à demander au prestataire. |
| **P2** | Le BPMN P01 utilise un unique participant AUAH avec couloir « Demandeur/Architecte ROKHAS » ; l'acteur externe serait plus strictement modélisé par un pool distinct et des flux de messages. | Présenter ce modèle comme une **simplification pédagogique** et non une modélisation exhaustive de la collaboration inter-organisations. |

## 9. Contrôle de maîtrise — avant le jour J

- [ ] Expliquer le contexte institutionnel et les **deux niveaux** sans lire les diapositives.
- [ ] Définir cartographie, urbanisation, gouvernance, As-Is/To-Be et le périmètre exclu.
- [ ] Reproduire les 5 objectifs SMART, les responsables et les contraintes.
- [ ] Lire la matrice RACI et reconnaître honnêtement la ligne sans A.
- [ ] Dessiner l'organigramme Direction → DET/DGUR/DAAF/IT.
- [ ] Expliquer les 5 vues, les 14 applications, les 5 MCD, les 12 flux et les 10 capacités.
- [ ] Calculer **6+4=10/12 = 83,3 %** et distinguer **11/12 = 91,7 %**.
- [ ] Faire la démo P01 (3 couloirs, 2 étapes de rupture, passerelle exclusive) **sans réseau** grâce au repli.
- [ ] Dire ce qui est **source BROME**, **hypothèse**, **estimation**, **projet cible**, **vérifié en production**.
- [ ] Répondre aux 35 questions ci-dessus sans confondre responsabilité institutionnelle et responsabilité SI.
- [ ] Faire un essai sur la **vraie présentation** utilisée (15 min PowerPoint ou 20 min Beamer).

## 10. Chemins de lecture prioritaires

1. `rapport/Rapport_GUSI_Urbanisation_SI_AUAH.pdf` — pages **7–21 du PDF**, plus annexe B page 47 pour les hypothèses.
2. `livrables/L1-fiche-de-cadrage.md` — cadrage autonome et RACI.
3. `docs/socle-factuel-auah.md` — chiffres et mise en garde sur l'ancien rapport étudiant.
4. `docs/methodologie-professeur.md` — vocabulaire attendu et grilles méthodologiques.
5. `data/auah_gusi_data.json` — `brome_benchmark`, `capabilities`, `applications`, `flows_as_is`.
6. `hopex/bpmn/P01_Instruction_Autorisations_AsIs.bpmn` — la démonstration.
7. `web/index.html`, `web/app.js`, `web/data.js`, `web/models.js` — visualisation et comportement du lecteur.

**Limite du présent guide :** révision documentaire et inspection des sources accessibles, sans audit terrain, sans test d'import dans une instance MEGA HOPEX, sans validation des textes réglementaires primaires et sans exécution du PowerPoint binaire de 15 minutes. Il ne remplace donc ni la recette logicielle, ni un contrôle documentaire de la soutenance finale.
