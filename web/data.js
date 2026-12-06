window.AUAH_DATA = {
  "metadata": {
    "project": "Urbanisation du SI et Schéma Directeur des Agences Urbaines — Cas AUAH",
    "institution": "Université Abdelmalek Essaâdi — ENSA Al Hoceima (TDIA3 – S5)",
    "module": "Gouvernance et Urbanisation des Systèmes d'Information",
    "professor": "Pr. Redouan ABAKOUY",
    "target_agency": "Agence Urbaine d'Al Hoceima (AUAH)",
    "network_scope": "29 Agences Urbaines sous tutelle MATNUHPV (hors Casablanca)",
    "horizon": "2027–2030 (4 ans / 4 vagues)",
    "currency": "kMAD"
  },
  "brome_benchmark": {
    "axes": [
      "Leadership & Stratégie",
      "Expérience Client",
      "Org. & Culture Digitale",
      "Data Analytics",
      "Technologie",
      "Innovation",
      "Communication Digitale"
    ],
    "auah": [
      74,
      44,
      29,
      72,
      43,
      30,
      53
    ],
    "network_avg": [
      64,
      62,
      61,
      59,
      58,
      52,
      50
    ],
    "global_auah": 49,
    "staff_auah": 50,
    "budget_auah_kmad": 40435,
    "ca_auah_kmad": 1008,
    "coverage_pct": 3
  },
  "maturity_5d": [
    {
      "dimension": "Stratégie & Alignement",
      "as_is": 3.0,
      "to_be": 4.5,
      "criticality": 3
    },
    {
      "dimension": "Gouvernance SI",
      "as_is": 1.5,
      "to_be": 4.0,
      "criticality": 3
    },
    {
      "dimension": "Architecture & Interopérabilité",
      "as_is": 1.5,
      "to_be": 4.0,
      "criticality": 3
    },
    {
      "dimension": "Données & SIG/Foncier",
      "as_is": 2.0,
      "to_be": 4.5,
      "criticality": 3
    },
    {
      "dimension": "Sécurité & Conformité",
      "as_is": 1.5,
      "to_be": 4.0,
      "criticality": 3
    }
  ],
  "capabilities": [
    {
      "code": "CAP-01",
      "name": "Planification urbaine (SDAU, PA, PDAR, PZ)",
      "domain": "Planification",
      "importance": 5,
      "maturity": 3,
      "owner": "DET / Div. Études"
    },
    {
      "code": "CAP-02",
      "name": "Gestion foncière, cadastrale & topographique (BDU)",
      "domain": "Foncier & SIG",
      "importance": 5,
      "maturity": 2,
      "owner": "DET / Div. Foncier & Topo"
    },
    {
      "code": "CAP-03",
      "name": "Instruction des autorisations (construire, lotir, morceler)",
      "domain": "Gestion Urbaine",
      "importance": 5,
      "maturity": 2,
      "owner": "DGUR / Div. Gestion Urbaine"
    },
    {
      "code": "CAP-04",
      "name": "Délivrance des Notes de Renseignements (<48h)",
      "domain": "Gestion Urbaine",
      "importance": 5,
      "maturity": 3,
      "owner": "DET / Sce Topographie"
    },
    {
      "code": "CAP-05",
      "name": "Suivi des grands projets & gestion des infractions (Loi 66-12)",
      "domain": "Gestion Urbaine",
      "importance": 4,
      "maturity": 2,
      "owner": "DGUR / Sce Contrôle"
    },
    {
      "code": "CAP-06",
      "name": "Relation usagers, e-services & réclamations",
      "domain": "Relation Usagers",
      "importance": 5,
      "maturity": 2,
      "owner": "Direction / DAAF"
    },
    {
      "code": "CAP-07",
      "name": "Gestion juridique, réglementaire & contentieux",
      "domain": "Juridique",
      "importance": 4,
      "maturity": 2,
      "owner": "DGUR / Div. Juridique"
    },
    {
      "code": "CAP-08",
      "name": "Veille territoriale, BI & pilotage stratégique",
      "domain": "Pilotage",
      "importance": 4,
      "maturity": 1,
      "owner": "Direction / Chargé Mission"
    },
    {
      "code": "CAP-09",
      "name": "Fonctions support (RH, Budget, Marchés, GEC, Archives)",
      "domain": "Support",
      "importance": 3,
      "maturity": 2,
      "owner": "DAAF"
    },
    {
      "code": "CAP-10",
      "name": "Sécurité, conformité (09-08/05-20) & continuité SI",
      "domain": "Socle SI",
      "importance": 5,
      "maturity": 1,
      "owner": "Service IT / RSSI"
    }
  ],
  "applications": [
    {
      "code": "APP-01",
      "hopex_name": "URB_Instruction_Rokhas",
      "name": "ROKHAS (rokhas.ma)",
      "family": "Workflow / E-Instruction",
      "function": "Guichet unique national d'instruction des autorisations d'urbanisme",
      "users": "Service Instruction, Communes, Architectes, Citoyens",
      "origin": "Plateforme nationale (DGCT)",
      "tech": "Web SaaS National (sans API ouverte aux AU)",
      "hosting": "Cloud national DGCT",
      "criticality": "CRITIQUE",
      "status_evidence": "Avéré (BROME & AUAH)",
      "cost_kmad": 0,
      "rto_h": 4,
      "val_metier": 5,
      "qual_tech": 3,
      "risque": 4,
      "time": "Investir",
      "strategy_6r": "Conserver",
      "strategy_detail": "Conserver (plateforme nationale imposée) et interfacer via connecteur API/ESB",
      "pos_zone_tobe": "Zone Échange",
      "pos_quartier_tobe": "Plateformes Nationales & Partenaires"
    },
    {
      "code": "APP-02",
      "hopex_name": "SIG_BDU_ArcGIS",
      "name": "ArcGIS Enterprise / Desktop + PostGIS (BDU)",
      "family": "SIG",
      "function": "Banque de Données Urbaines (BDU), analyse spatiale, couches PA/CAUA",
      "users": "Service IT, Topographie, Études, Urbanisme",
      "origin": "Éditeur (Esri) + Open Source (PostGIS)",
      "tech": "ArcGIS + PostgreSQL/PostGIS (Lambert Maroc)",
      "hosting": "On-Premise (serveur local AUAH)",
      "criticality": "CRITIQUE",
      "status_evidence": "Avéré (AUAH & BROME)",
      "cost_kmad": 320,
      "rto_h": 4,
      "val_metier": 5,
      "qual_tech": 3,
      "risque": 3,
      "time": "Investir",
      "strategy_6r": "Replateformer",
      "strategy_detail": "Replateformer vers Cloud souverain mutualisé + couplage API avec Instruction & E-Note",
      "pos_zone_tobe": "Zone Référentiel",
      "pos_quartier_tobe": "Référentiel Foncier, Parcellaire & SIG (BDU)"
    },
    {
      "code": "APP-03",
      "hopex_name": "SIG_DAO_AutoCAD",
      "name": "AutoCAD / AutoCAD Map 3D",
      "family": "SIG / DAO",
      "function": "Production et contrôle des plans topographiques et d'aménagement (DWG)",
      "users": "Service Topographie, Service Urbanisme",
      "origin": "Éditeur (Autodesk)",
      "tech": "Postes clients Windows (DWG)",
      "hosting": "Local (Postes de travail)",
      "criticality": "IMPORTANT",
      "status_evidence": "Avéré (AUAH)",
      "cost_kmad": 110,
      "rto_h": 24,
      "val_metier": 4,
      "qual_tech": 3,
      "risque": 2,
      "time": "Investir",
      "strategy_6r": "Conserver",
      "strategy_detail": "Conserver en ajoutant une moulinette automatisée DWG->SHP/PostGIS (bonne pratique AU Oujda)",
      "pos_zone_tobe": "Zone Opération",
      "pos_quartier_tobe": "Planification Urbaine & Études"
    },
    {
      "code": "APP-04",
      "hopex_name": "EXG_Portail_AUAH",
      "name": "Portail Web & E-Services AUAH (auah.ma)",
      "family": "E-Services",
      "function": "8 e-services (NR, pré-instruction, vente docs, réclamations, paiement CB, BOé, AO, géoportail)",
      "users": "Citoyens, Architectes, Promoteurs, DAAF",
      "origin": "Prestataire externe (sans TMA continue confirmée)",
      "tech": "CMS / Web PHP (hypothèse à valider)",
      "hosting": "Hébergeur web / Local",
      "criticality": "CRITIQUE",
      "status_evidence": "Avéré (BROME Fig. 12)",
      "cost_kmad": 140,
      "rto_h": 8,
      "val_metier": 5,
      "qual_tech": 2,
      "risque": 4,
      "time": "Migrer",
      "strategy_6r": "Refondre",
      "strategy_detail": "Refondre sur le portail e-services mutualisé (parcours 100% bout-en-bout, prise RDV, suivi commissions)",
      "pos_zone_tobe": "Zone Échange",
      "pos_quartier_tobe": "Portail Usagers & E-Services"
    },
    {
      "code": "APP-05",
      "hopex_name": "URB_NoteRens_ENote",
      "name": "Module E-Note & Géoportail Local",
      "family": "E-Services / SIG",
      "function": "Demande et génération des Notes de Renseignements Urbanistiques (délai 48h)",
      "users": "Service Topographie, Citoyens, Notaires, Architectes",
      "origin": "Développement spécifique",
      "tech": "WebSIG couplé partiellement à la BDU",
      "hosting": "On-Premise (serveur local AUAH)",
      "criticality": "CRITIQUE",
      "status_evidence": "Avéré (BROME & AUAH)",
      "cost_kmad": 90,
      "rto_h": 4,
      "val_metier": 5,
      "qual_tech": 2,
      "risque": 3,
      "time": "Migrer",
      "strategy_6r": "Refondre",
      "strategy_detail": "Refondre en service automatisé relié au Référentiel Foncier vecteur + signature électronique Loi 43-20",
      "pos_zone_tobe": "Zone Opération",
      "pos_quartier_tobe": "Gestion Urbaine & Renseignements"
    },
    {
      "code": "APP-06",
      "hopex_name": "URB_Suivi_Interne",
      "name": "SI Métier Interne AUAH (Suivi dossiers, Études, Infractions, Facturation)",
      "family": "Gestion Métier",
      "function": "Suivi interne des dossiers (ressaisie ROKHAS), études, infractions, marchés, facturation/encaissement",
      "users": "DGUR, DET, DAAF",
      "origin": "Développement interne / prestataire local",
      "tech": "Application web/desktop legacy (hypothèse H-05)",
      "hosting": "On-Premise (serveur local AUAH)",
      "criticality": "CRITIQUE",
      "status_evidence": "Avéré (BROME 9/10 modules)",
      "cost_kmad": 260,
      "rto_h": 8,
      "val_metier": 5,
      "qual_tech": 2,
      "risque": 4,
      "time": "Migrer",
      "strategy_6r": "Racheter",
      "strategy_detail": "Remplacer par le socle ERP/Métier mutualisé AU (connecté API à ROKHAS, supprimant la ressaisie)",
      "pos_zone_tobe": "Zone Opération",
      "pos_quartier_tobe": "Gestion Urbaine & Renseignements"
    },
    {
      "code": "APP-07",
      "hopex_name": "EXG_Geoportail_Taamir",
      "name": "TAAMIR (taamir.gov.ma)",
      "family": "SIG National",
      "function": "Géoportail national de l'urbanisme (consultation PA Raster, investissement)",
      "users": "Grand public, Investisseurs, MATNUHPV, AUAH",
      "origin": "Plateforme nationale (MATNUHPV / DATU)",
      "tech": "WebSIG National (PA Raster uniquement)",
      "hosting": "Cloud national MATNUHPV",
      "criticality": "IMPORTANT",
      "status_evidence": "Avéré (BROME p. 35–36)",
      "cost_kmad": 0,
      "rto_h": 24,
      "val_metier": 4,
      "qual_tech": 2,
      "risque": 2,
      "time": "Migrer",
      "strategy_6r": "Conserver",
      "strategy_detail": "Conserver et alimenter automatiquement en couches Vecteur + Cadastre depuis le socle SIG mutualisé",
      "pos_zone_tobe": "Zone Échange",
      "pos_quartier_tobe": "Plateformes Nationales & Partenaires"
    },
    {
      "code": "APP-08",
      "hopex_name": "EXG_Reclamation_Chikaya",
      "name": "CHIKAYA (chikaya.ma)",
      "family": "E-Services National",
      "function": "Portail national de gestion des réclamations citoyennes",
      "users": "Citoyens, Chargé de Mission, Juridique",
      "origin": "Plateforme nationale",
      "tech": "Web SaaS National",
      "hosting": "Cloud national",
      "criticality": "STANDARD",
      "status_evidence": "Avéré (BROME & AUAH)",
      "cost_kmad": 0,
      "rto_h": 48,
      "val_metier": 3,
      "qual_tech": 3,
      "risque": 2,
      "time": "Tolérer",
      "strategy_6r": "Conserver",
      "strategy_detail": "Conserver et connecter via API à la GEC/GED cible pour supprimer le registre papier",
      "pos_zone_tobe": "Zone Échange",
      "pos_quartier_tobe": "Plateformes Nationales & Partenaires"
    },
    {
      "code": "APP-09",
      "hopex_name": "SUP_Courrier_GEC",
      "name": "Bureau d'Ordre Électronique / GEC",
      "family": "GED / GEC",
      "function": "Enregistrement et circulation du courrier entrant/sortant",
      "users": "Direction, Secrétariat, Tous services",
      "origin": "Progiciel / Prestataire",
      "tech": "Web interne",
      "hosting": "On-Premise (serveur local AUAH)",
      "criticality": "IMPORTANT",
      "status_evidence": "Avéré (BROME & AUAH)",
      "cost_kmad": 85,
      "rto_h": 12,
      "val_metier": 4,
      "qual_tech": 3,
      "risque": 2,
      "time": "Investir",
      "strategy_6r": "Replateformer",
      "strategy_detail": "Replateformer et intégrer au socle GED + E-Parapheur mutualisé (Loi 43-20)",
      "pos_zone_tobe": "Zone Ressources",
      "pos_quartier_tobe": "Courrier, GED & Archives"
    },
    {
      "code": "APP-10",
      "hopex_name": "SUP_Archives_GED",
      "name": "Archivage Électronique & Dossiers Numérisés",
      "family": "GED / Archives",
      "function": "Stockage des plans d'urbanisme (10 ans), PV et pièces de dossiers",
      "users": "DAAF (Documentation), Urbanisme, Juridique",
      "origin": "Hétérogène / Partages fichiers locaux",
      "tech": "Partages réseau + base locale sans politique normée",
      "hosting": "On-Premise (serveur local AUAH)",
      "criticality": "IMPORTANT",
      "status_evidence": "Hypothèse H-06 (partiel)",
      "cost_kmad": 70,
      "rto_h": 24,
      "val_metier": 4,
      "qual_tech": 1,
      "risque": 5,
      "time": "Migrer",
      "strategy_6r": "Racheter",
      "strategy_detail": "Remplacer par une GED/SAE mutualisée normée avec plan de classement et conservation légale 10 ans+",
      "pos_zone_tobe": "Zone Ressources",
      "pos_quartier_tobe": "Courrier, GED & Archives"
    },
    {
      "code": "APP-11",
      "hopex_name": "SUP_Finance_Compta",
      "name": "Gestion Budgétaire, Comptable & Marchés",
      "family": "Gestion Administrative & Financière",
      "function": "Exécution budgétaire (40,44 MDH), comptabilité, marchés publics, recouvrement",
      "users": "DAAF (Service Budget, Marchés & Équipement)",
      "origin": "Progiciel local (Odoo évoqué en cible AUAH)",
      "tech": "Client/Serveur ou Web local (hypothèse H-02)",
      "hosting": "On-Premise (serveur local AUAH)",
      "criticality": "IMPORTANT",
      "status_evidence": "Hypothèse H-07",
      "cost_kmad": 180,
      "rto_h": 24,
      "val_metier": 4,
      "qual_tech": 2,
      "risque": 3,
      "time": "Migrer",
      "strategy_6r": "Racheter",
      "strategy_detail": "Remplacer par le module Finance/Marchés de l'ERP support mutualisé du réseau AU",
      "pos_zone_tobe": "Zone Ressources",
      "pos_quartier_tobe": "Finances, Budget & Marchés"
    },
    {
      "code": "APP-12",
      "hopex_name": "SUP_RH_Paie",
      "name": "Gestion RH & Paie (50 agents)",
      "family": "Gestion Administrative & Financière",
      "function": "Paie, congés, carrières, formations des 50 ressources",
      "users": "DAAF (Service Personnel & Formation)",
      "origin": "Progiciel paie local + tableurs",
      "tech": "Client/Serveur local (Agirh/Payfit non vérifiés)",
      "hosting": "On-Premise (serveur local AUAH)",
      "criticality": "STANDARD",
      "status_evidence": "Hypothèse H-08",
      "cost_kmad": 95,
      "rto_h": 48,
      "val_metier": 3,
      "qual_tech": 2,
      "risque": 3,
      "time": "Éliminer",
      "strategy_6r": "Racheter",
      "strategy_detail": "Éliminer le progiciel isolé et basculer sur le SIRH mutualisé des 29 AU (incluant suivi formations)",
      "pos_zone_tobe": "Zone Ressources",
      "pos_quartier_tobe": "Ressources Humaines & Compétences"
    },
    {
      "code": "APP-13",
      "hopex_name": "SUP_Messagerie_Collab",
      "name": "Messagerie & Outils Collaboratifs",
      "family": "Messagerie / Bureautique",
      "function": "Courriel institutionnel et échanges internes/externes",
      "users": "Tous les 50 agents AUAH",
      "origin": "Serveur mail basique + usages WhatsApp/perso",
      "tech": "Messagerie locale / Webmail non sécurisé",
      "hosting": "Hébergement mutualisé / On-Premise",
      "criticality": "IMPORTANT",
      "status_evidence": "Avéré risque réseau (BROME p. 32)",
      "cost_kmad": 65,
      "rto_h": 8,
      "val_metier": 3,
      "qual_tech": 2,
      "risque": 4,
      "time": "Éliminer",
      "strategy_6r": "Racheter",
      "strategy_detail": "Remplacer par une suite collaborative professionnelle souveraine avec MFA et politique anti-Shadow IT",
      "pos_zone_tobe": "Zone Ressources",
      "pos_quartier_tobe": "Collaboration & Intranet"
    },
    {
      "code": "APP-14",
      "hopex_name": "URB_Shadow_Bureautique",
      "name": "Outils Bureautiques & Registres Manuels (Excel / Registres papier)",
      "family": "SI Fantôme (Shadow IT)",
      "function": "Suivi commissions, registres réclamations, statistiques ministérielles, suivi PV infractions",
      "users": "Tous services (DGUR, DET, DAAF)",
      "origin": "Développements ad hoc Excel / Word / Papier",
      "tech": "Fichiers locaux non versionnés sur postes",
      "hosting": "Postes individuels (46 fixes / 7 portables)",
      "criticality": "FAIBLE",
      "status_evidence": "Avéré (BROME p. 128, 130, 139)",
      "cost_kmad": 45,
      "rto_h": 72,
      "val_metier": 2,
      "qual_tech": 1,
      "risque": 5,
      "time": "Éliminer",
      "strategy_6r": "Retirer",
      "strategy_detail": "Retirer progressivement par reprise des fonctions dans le SI métier, la GED et l'entrepôt BI",
      "pos_zone_tobe": "Retiré (Éliminé)",
      "pos_quartier_tobe": "Repris par Zone Opération & Décisionnelle"
    }
  ],
  "flows_as_is": [
    {
      "code": "F01",
      "source": "APP-01",
      "target": "APP-06",
      "object": "Dossiers d'instruction & avis",
      "mode": "MANUEL",
      "freq": "Quotidien",
      "violation": "Ressaisie manuelle complète + impression/paraphe (R3, R2)"
    },
    {
      "code": "F02",
      "source": "APP-01",
      "target": "APP-02",
      "object": "Localisation / emprise projets autorisés",
      "mode": "MANUEL",
      "freq": "Hebdomadaire",
      "violation": "Pas d'historique parcellaire ni sync SIG (R2, R3)"
    },
    {
      "code": "F03",
      "source": "APP-03",
      "target": "APP-02",
      "object": "Plans topo & PA (DWG -> SHP)",
      "mode": "FICHIER",
      "freq": "Mensuel",
      "violation": "Conversion manuelle, perte de précision topologique (R3)"
    },
    {
      "code": "F04",
      "source": "APP-02",
      "target": "APP-05",
      "object": "Couches PA / Zonage pour NR",
      "mode": "SEMI-AUTO",
      "freq": "Mensuel",
      "violation": "Synchronisation différée, risque de données non à jour (R2)"
    },
    {
      "code": "F05",
      "source": "APP-04",
      "target": "APP-05",
      "object": "Demandes de Note de Renseignement",
      "mode": "AUTO",
      "freq": "Temps réel",
      "violation": "Conforme partiellement (pas de SSO unifié R4)"
    },
    {
      "code": "F06",
      "source": "APP-04",
      "target": "APP-06",
      "object": "Paiements CB & pré-instructions",
      "mode": "FICHIER",
      "freq": "Quotidien",
      "violation": "Rapprochement comptable semi-manuel (R3)"
    },
    {
      "code": "F07",
      "source": "APP-02",
      "target": "APP-07",
      "object": "Plans d'Aménagement homologués",
      "mode": "FICHIER",
      "freq": "Ponctuel",
      "violation": "Envoi Raster uniquement, perte d'attributs vecteurs (R3)"
    },
    {
      "code": "F08",
      "source": "APP-08",
      "target": "APP-14",
      "object": "Réclamations citoyennes",
      "mode": "MANUEL",
      "freq": "Quotidien",
      "violation": "Retranscription sur registre physique papier (R3, R2)"
    },
    {
      "code": "F09",
      "source": "APP-06",
      "target": "APP-11",
      "object": "États de facturation / redevances",
      "mode": "MANUEL",
      "freq": "Mensuel",
      "violation": "Double saisie facturation -> comptabilité (R3)"
    },
    {
      "code": "F10",
      "source": "APP-06",
      "target": "APP-14",
      "object": "Indicateurs et statistiques tutelle",
      "mode": "MANUEL",
      "freq": "Trimestriel",
      "violation": "Consolidation Excel manuelle sujette aux erreurs (R2, R3)"
    },
    {
      "code": "F11",
      "source": "APP-09",
      "target": "APP-10",
      "object": "Courriers & autorisations à archiver",
      "mode": "MANUEL",
      "freq": "Quotidien",
      "violation": "Archivage non normé, pas de lien dossier/parcelle (R2)"
    },
    {
      "code": "F12",
      "source": "APP-12",
      "target": "APP-11",
      "object": "Écritures de paie (50 agents)",
      "mode": "FICHIER",
      "freq": "Mensuel",
      "violation": "Import fichier plat non tracé (R3)"
    }
  ],
  "scenarios": {
    "criteria": [
      {
        "name": "Alignement stratégique",
        "weight": 0.25,
        "weight_alt": 0.2
      },
      {
        "name": "Valeur métier & usagers",
        "weight": 0.25,
        "weight_alt": 0.2
      },
      {
        "name": "Maîtrise des coûts (5=écon.)",
        "weight": 0.2,
        "weight_alt": 0.35
      },
      {
        "name": "Maîtrise des risques (5=sûr)",
        "weight": 0.15,
        "weight_alt": 0.15
      },
      {
        "name": "Faisabilité & délai",
        "weight": 0.15,
        "weight_alt": 0.1
      }
    ],
    "options": [
      {
        "code": "S1",
        "name": "Fil de l'eau (Maintien local minimal)",
        "summary": "Conservation du SI local actuel, correctifs sécurité minimaux, aucune intégration API ROKHAS ni mutualisation.",
        "scores": [
          1.5,
          1.5,
          4.0,
          1.5,
          4.5
        ],
        "capex_kmad": 950,
        "opex_4y_kmad": 6608
      },
      {
        "code": "S2",
        "name": "Modernisation hybride mutualisée (Recommandé)",
        "summary": "Socle commun réseau (Cloud souverain, Bus/API ROKHAS, GED, ERP support, IAM) + extensions locales AUAH (CAUA sismique, BDU/SIG) en 4 vagues progressives.",
        "scores": [
          4.5,
          4.5,
          3.8,
          4.2,
          4.0
        ],
        "capex_kmad": 3790,
        "opex_4y_kmad": 4480
      },
      {
        "code": "S3",
        "name": "Refonte complète autonome (Big Bang AUAH)",
        "summary": "Reconstruction intégrale et spécifique de toutes les briques à l'échelle de l'AUAH seule, incluant IA/Drone/Data Lake dédiés.",
        "scores": [
          3.5,
          4.2,
          1.5,
          2.0,
          1.8
        ],
        "capex_kmad": 7800,
        "opex_4y_kmad": 6400
      }
    ]
  },
  "lots": [
    {
      "code": "L01",
      "name": "Conformité Loi 09-08 (CNDP) & PSSI / Audit Sécurité (Loi 05-20)",
      "wave": "V1",
      "year": "2027 (S1)",
      "cost_kmad": 220,
      "value": 5,
      "risk": 2,
      "deps": [],
      "owner": "RSSI / Juridique"
    },
    {
      "code": "L02",
      "name": "Messagerie souveraine, MFA & Annuaire IAM / SSO (Keycloak/AD)",
      "wave": "V1",
      "year": "2027 (S1)",
      "cost_kmad": 260,
      "value": 5,
      "risk": 2,
      "deps": [
        "L01"
      ],
      "owner": "Service IT"
    },
    {
      "code": "L03",
      "name": "Quick Win : Moulinette DWG->SHP, Parc mobile (+15 portables) & Formation",
      "wave": "V1",
      "year": "2027 (S2)",
      "cost_kmad": 240,
      "value": 4,
      "risk": 1,
      "deps": [],
      "owner": "DAAF / Service IT"
    },
    {
      "code": "L04",
      "name": "Migration Cloud Souverain DGSSI & PRA/Sauvegarde externalisée",
      "wave": "V2",
      "year": "2027–2028",
      "cost_kmad": 480,
      "value": 5,
      "risk": 3,
      "deps": [
        "L01",
        "L02"
      ],
      "owner": "MATNUHPV / Service IT"
    },
    {
      "code": "L05",
      "name": "Socle d'intégration (API Gateway / Bus ESB) & Connecteur ROKHAS / Chikaya",
      "wave": "V2",
      "year": "2028 (S1)",
      "cost_kmad": 450,
      "value": 5,
      "risk": 4,
      "deps": [
        "L02",
        "L04"
      ],
      "owner": "MATNUHPV / DGCT / IT"
    },
    {
      "code": "L06",
      "name": "Référentiel Foncier & Parcellaire Unique (BDU PostGIS Vecteur + ANCFCC)",
      "wave": "V2",
      "year": "2028 (S1–S2)",
      "cost_kmad": 420,
      "value": 5,
      "risk": 3,
      "deps": [
        "L04",
        "L05"
      ],
      "owner": "DET / Foncier & Topo"
    },
    {
      "code": "L07",
      "name": "GED Normée, E-Parapheur (Loi 43-20) & Intégration GEC / Archives 10 ans",
      "wave": "V2",
      "year": "2028 (S2)",
      "cost_kmad": 320,
      "value": 4,
      "risk": 2,
      "deps": [
        "L02",
        "L04"
      ],
      "owner": "DAAF / DGUR"
    },
    {
      "code": "L08",
      "name": "Refonte Portail E-Services (auah.ma) & E-Note 100% automatisée (<48h)",
      "wave": "V3",
      "year": "2029 (S1)",
      "cost_kmad": 340,
      "value": 5,
      "risk": 2,
      "deps": [
        "L05",
        "L06",
        "L07"
      ],
      "owner": "DGUR / DET"
    },
    {
      "code": "L09",
      "name": "Déploiement SI Métier Mutualisé AU (Instruction, CAUA, Facturation) & Arrêt Shadow IT",
      "wave": "V3",
      "year": "2029 (S1–S2)",
      "cost_kmad": 380,
      "value": 5,
      "risk": 3,
      "deps": [
        "L05",
        "L06",
        "L07"
      ],
      "owner": "DGUR / DET"
    },
    {
      "code": "L10",
      "name": "Mutualisation ERP Support (Budget, Marchés, SIRH/Paie) & Décommissionnement legacy",
      "wave": "V3",
      "year": "2029 (S2)",
      "cost_kmad": 260,
      "value": 4,
      "risk": 2,
      "deps": [
        "L02",
        "L04"
      ],
      "owner": "DAAF"
    },
    {
      "code": "L11",
      "name": "Entrepôt de Données, Veille Urbaine (Imagerie/SIG) & Tableaux de Bord BI",
      "wave": "V4",
      "year": "2030 (S1)",
      "cost_kmad": 240,
      "value": 4,
      "risk": 2,
      "deps": [
        "L06",
        "L09"
      ],
      "owner": "Direction / DET"
    },
    {
      "code": "L12",
      "name": "Optimisation continue, Alimentation Vecteur TAAMIR & Certification ISO 27001 ciblée",
      "wave": "V4",
      "year": "2030 (S2)",
      "cost_kmad": 180,
      "value": 4,
      "risk": 2,
      "deps": [
        "L01",
        "L04",
        "L11"
      ],
      "owner": "RSSI / Direction"
    }
  ],
  "waves": [
    {
      "code": "V1",
      "name": "Vague 1 — Gains rapides, Sécurité & Conformité",
      "period": "2027 (M1–M12)",
      "capex_kmad": 720,
      "opex_kmad": 1240,
      "inaction_kmad": 1533
    },
    {
      "code": "V2",
      "name": "Vague 2 — Fondations (Cloud, API, Référentiel Foncier, GED)",
      "period": "2028 (M13–M24)",
      "capex_kmad": 1670,
      "opex_kmad": 1150,
      "inaction_kmad": 1610
    },
    {
      "code": "V3",
      "name": "Vague 3 — Transformation Métier & Mutualisation",
      "period": "2029 (M25–M36)",
      "capex_kmad": 980,
      "opex_kmad": 1060,
      "inaction_kmad": 1690
    },
    {
      "code": "V4",
      "name": "Vague 4 — Optimisation, BI & Veille Urbaine",
      "period": "2030 (M37–M48)",
      "capex_kmad": 420,
      "opex_kmad": 1030,
      "inaction_kmad": 1775
    }
  ],
  "raci_governance": [
    {
      "decision": "Approuver le Schéma Directeur SI (SDSI) et sa révision annuelle",
      "Sponsor": "A",
      "ComiteArchi": "C",
      "ServiceIT": "R",
      "RSSI": "C",
      "Metiers": "C"
    },
    {
      "decision": "Prioriser le portefeuille de projets et arbitrer le budget annuel",
      "Sponsor": "A",
      "ComiteArchi": "R",
      "ServiceIT": "C",
      "RSSI": "C",
      "Metiers": "C"
    },
    {
      "decision": "Délivrer le permis de construire et valider une dérogation d'architecture",
      "Sponsor": "I",
      "ComiteArchi": "A",
      "ServiceIT": "R",
      "RSSI": "C",
      "Metiers": "C"
    },
    {
      "decision": "Accepter un risque cyber ou CNDP majeur résiduel",
      "Sponsor": "A",
      "ComiteArchi": "C",
      "ServiceIT": "C",
      "RSSI": "R",
      "Metiers": "I"
    },
    {
      "decision": "Choisir un fournisseur / solution mutualisée (Cahier des charges & choix)",
      "Sponsor": "A",
      "ComiteArchi": "C",
      "ServiceIT": "R",
      "RSSI": "C",
      "Metiers": "R"
    },
    {
      "decision": "Définir et valider les règles qualité d'une donnée maître (Data Ownership)",
      "Sponsor": "I",
      "ComiteArchi": "C",
      "ServiceIT": "C",
      "RSSI": "C",
      "Metiers": "A/R"
    }
  ],
  "kpis": [
    {
      "code": "KPI-01",
      "name": "Part des flux critiques passant par API/Bus (0 ressaisie)",
      "axis": "Architecture",
      "as_is": "8% (1/12)",
      "target": "100%",
      "freq": "Trimestrielle",
      "owner": "Urbaniste / IT"
    },
    {
      "code": "KPI-02",
      "name": "Délai moyen de délivrance Note de Renseignement",
      "axis": "Valeur Métier",
      "as_is": "72h (estimé)",
      "target": "< 24h (légal 48h)",
      "freq": "Mensuelle",
      "owner": "DET / Topographie"
    },
    {
      "code": "KPI-03",
      "name": "Taux de PA en format vecteur reliés au référentiel foncier",
      "axis": "Données & SIG",
      "as_is": "35% (estimé)",
      "target": "100%",
      "freq": "Trimestrielle",
      "owner": "DET / Foncier"
    },
    {
      "code": "KPI-04",
      "name": "Taux de conformité Loi 09-08 (traitements déclarés CNDP)",
      "axis": "Conformité",
      "as_is": "15% (estimé)",
      "target": "100%",
      "freq": "Semestrielle",
      "owner": "DPO / Juridique"
    },
    {
      "code": "KPI-05",
      "name": "Disponibilité & RTO des services critiques (Cloud souverain)",
      "axis": "Sécurité",
      "as_is": "95% / RTO > 48h",
      "target": "≥ 99,5% / RTO ≤ 4h",
      "freq": "Mensuelle",
      "owner": "RSSI / IT"
    },
    {
      "code": "KPI-06",
      "name": "Taux de projets soumis au permis de construire d'architecture",
      "axis": "Gouvernance",
      "as_is": "0%",
      "target": "100%",
      "freq": "Trimestrielle",
      "owner": "Comité Architecture"
    },
    {
      "code": "KPI-07",
      "name": "Ratio budget BUILD / RUN du SI AUAH",
      "axis": "Finances",
      "as_is": "15% / 85%",
      "target": "35% / 65%",
      "freq": "Annuelle",
      "owner": "DAAF / Sponsor"
    },
    {
      "code": "KPI-08",
      "name": "Score de maturité Organisation & Culture Digitale (BROME)",
      "axis": "Humain",
      "as_is": "29 / 100",
      "target": "≥ 65 / 100",
      "freq": "Annuelle",
      "owner": "Direction / DAAF"
    },
    {
      "code": "KPI-09",
      "name": "Taux de dématérialisation bout-en-bout des e-services",
      "axis": "Usagers",
      "as_is": "45%",
      "target": "100%",
      "freq": "Semestrielle",
      "owner": "DGUR / IT"
    },
    {
      "code": "KPI-10",
      "name": "Nombre d'applications redondantes / Shadow IT actives",
      "axis": "Rationalisation",
      "as_is": "4+",
      "target": "0",
      "freq": "Semestrielle",
      "owner": "Service IT"
    }
  ]
};
