"""Generate MEGA HOPEX importable kit (6 CSVs, ArchiMate 3.1 Open Exchange XML with As-Is & To-Be views,
and standards-compliant multi-pool BPMN 2.0 XMLs with Message Flows and BPMN-DI coordinates)
from data/auah_gusi_data.json and data/traceability.json.
"""
import csv
import json
import os
import xml.etree.ElementTree as ET
from xml.dom import minidom

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(ROOT, "data", "auah_gusi_data.json")
TRACE_PATH = os.path.join(ROOT, "data", "traceability.json")
HOPEX_DIR = os.path.join(ROOT, "hopex")
CSV_DIR = os.path.join(HOPEX_DIR, "csv")
ARCHI_DIR = os.path.join(HOPEX_DIR, "archimate")
BPMN_DIR = os.path.join(HOPEX_DIR, "bpmn")

for d in (CSV_DIR, ARCHI_DIR, BPMN_DIR):
    os.makedirs(d, exist_ok=True)

with open(DATA_PATH, "r", encoding="utf-8") as f:
    DATA = json.load(f)

with open(TRACE_PATH, "r", encoding="utf-8") as f:
    TRACE = json.load(f)


def write_csv(filename, headers, rows):
    path = os.path.join(CSV_DIR, filename)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(headers)
        w.writerows(rows)
    return path


def generate_csvs():
    # 1. Applications Portfolio + TIME + 6R
    app_headers = [
        "Code", "Nom_HOPEX", "Nom_Application", "Famille", "Fonction", "Utilisateurs",
        "Origine_Editeur", "Technologie", "Hebergement", "Criticite", "Classe_Preuve",
        "Statut_Preuve", "Cout_Annuel_kMAD", "RTO_Heures", "Valeur_Metier_1_5",
        "Qualite_Tech_1_5", "Risque_1_5", "Classement_TIME", "Strategie_6R",
        "Justification_6R", "Lot_Cible", "Zone_POS_ToBe", "Quartier_POS_ToBe"
    ]
    app_rows = [
        [
            a["code"], a["hopex_name"], a["name"], a["family"], a["function"], a["users"],
            a["origin"], a["tech"], a["hosting"], a["criticality"], a["evidence_class"],
            a["status_evidence"], a["cost_kmad"], a["rto_h"], a["val_metier"],
            a["qual_tech"], a["risque"], a["time"], a["strategy_6r"],
            a["strategy_detail"], a["lot_target"], a["pos_zone_tobe"], a["pos_quartier_tobe"]
        ]
        for a in DATA["applications"]
    ]
    write_csv("01_applications_portfolio_TIME_6R.csv", app_headers, app_rows)

    # 2. Flows As-Is -> To-Be
    app_map = {a["code"]: a["hopex_name"] for a in DATA["applications"]}
    flow_headers = [
        "Code_Flux", "Source_Code", "Source_HOPEX", "Cible_Code", "Cible_HOPEX",
        "Objet_Echange", "Mode_Actuel", "Frequence", "Classe_Preuve",
        "Anomalie_Regle_Violee", "Mode_Cible_ToBe"
    ]
    flow_rows = [
        [
            fl["code"], fl["source"], app_map[fl["source"]], fl["target"], app_map[fl["target"]],
            fl["object"], fl["mode"], fl["freq"], fl["evidence_class"], fl["violation"],
            "API REST / Bus ESB (OpenAPI 3 / OGC GeoJSON)"
        ]
        for fl in DATA["flows_as_is"]
    ]
    write_csv("02_flux_interfaces_AsIs_ToBe.csv", flow_headers, flow_rows)

    # 3. Capabilities
    cap_headers = ["Code", "Capacite_Metier", "Domaine", "Proprietaire", "Importance_1_5", "Maturite_AsIs_1_5", "Ecart", "Priorite"]
    cap_rows = []
    for c in DATA["capabilities"]:
        gap = c["importance"] - c["maturity"]
        prio = "Critique" if gap >= 3 else ("Haute" if gap == 2 else "Moderee")
        cap_rows.append([c["code"], c["name"], c["domain"], c["owner"], c["importance"], c["maturity"], gap, prio])
    write_csv("03_capacites_metier_maturite.csv", cap_headers, cap_rows)

    # 4. Lots & Roadmap SDSI (all 12 required attributes)
    lot_headers = [
        "Code_Lot", "Intitule", "Vague", "Periode", "Cout_CAPEX_kMAD", "Valeur_1_5",
        "Risque_1_5", "Dependances", "Responsable", "Objectifs_SMART",
        "Composants_ToBe", "Benefices_Attendus", "Criteres_Acceptation", "Risques", "KPIs"
    ]
    lot_rows = [
        [
            l["code"], l["name"], l["wave"], l["year"], l["cost_kmad"], l["value"],
            l["risk"], ", ".join(l["deps"]) or "Aucune", l["owner"],
            ", ".join(l["objectives"]), ", ".join(l["components"]), l["benefits"],
            l["acceptance_criteria"], ", ".join(l["risks"]), ", ".join(l["kpis"])
        ]
        for l in DATA["lots"]
    ]
    write_csv("04_lots_projets_roadmap_SDSI.csv", lot_headers, lot_rows)

    # 5. KPIs Governance
    kpi_headers = ["Code", "Indicateur", "Axe", "Valeur_Depart_AsIs", "Cible_ToBe", "Frequence", "Responsable", "Objectifs_SMART"]
    kpi_rows = [
        [k["code"], k["name"], k["axis"], k["as_is"], k["target"], k["freq"], k["owner"], ", ".join(k["objectives"])]
        for k in DATA["kpis"]
    ]
    write_csv("05_indicateurs_gouvernance_KPI.csv", kpi_headers, kpi_rows)

    # 6. End-to-end Traceability
    trc_headers = [
        "ID", "Source_Primaire", "Classe_Preuve", "Constat_AsIs", "Diagnostic",
        "Objectif_SMART", "Exigence", "Principes_TOGAF", "Composants_ToBe",
        "Lot_SDSI", "Budget_kMAD", "Responsable", "KPIs", "Critere_Acceptation"
    ]
    trc_rows = [
        [
            t["id"], t["source_id"], t["evidence_class"], t["constat_asis"], t["diagnostic"],
            t["objective_id"], t["requirement"], ", ".join(t["principles"]), ", ".join(t["tobe_components"]),
            t["lot_id"], t["budget_kmad"], t["owner"], ", ".join(t["kpis"]), t["acceptance_criteria"]
        ]
        for t in TRACE["chains"]
    ]
    write_csv("06_matrice_tracabilite_bout_en_bout.csv", trc_headers, trc_rows)


def generate_archimate_xml():
    """Generate a valid ArchiMate 3.1 Open Exchange Format XML with As-Is/To-Be separation
    and 2 pre-built graphical views importable in MEGA HOPEX EA/ITA and Archi.
    """
    ns = "http://www.opengroup.org/xsd/archimate/3.0/"
    xsi = "http://www.w3.org/2001/XMLSchema-instance"
    ET.register_namespace("", ns)
    ET.register_namespace("xsi", xsi)

    model = ET.Element(
        f"{{{ns}}}model",
        {
            "identifier": "id-model-auah-gusi-2026",
            f"{{{xsi}}}schemaLocation": f"{ns} http://www.opengroup.org/xsd/archimate/3.1/archimate3_Diagram.xsd",
        },
    )
    name = ET.SubElement(model, f"{{{ns}}}name", {"xml:lang": "fr"})
    name.text = "AUAH — Urbanisation SI et Schéma Directeur 2027–2030 (ArchiMate 3.1)"

    elements = ET.SubElement(model, f"{{{ns}}}elements")

    def add_el(el_id, el_type, el_name, doc=""):
        el = ET.SubElement(elements, f"{{{ns}}}element", {"identifier": el_id, f"{{{xsi}}}type": el_type})
        n = ET.SubElement(el, f"{{{ns}}}name", {"xml:lang": "fr"})
        n.text = el_name
        if doc:
            d = ET.SubElement(el, f"{{{ns}}}documentation", {"xml:lang": "fr"})
            d.text = doc

    # Explicit As-Is vs To-Be Groupings
    add_el("id-GRP-ASIS", "Grouping", "Architecture Existante (As-Is 2026)", "Portefeuille actuel de 14 applications (1 460 kMAD/an) et 12 flux dominés par les ruptures manuelles.")
    add_el("id-GRP-TOBE", "Grouping", "Architecture Cible Urbanisée (To-Be 2030 — Scénario S2)", "Socle hybride mutualisé MATNUHPV (Cloud DGSSI, API Gateway, BDU Vecteur, GED 43-20, IAM/SSO, BI).")

    # Capabilities (Strategy Layer)
    for c in DATA["capabilities"]:
        gap = c["importance"] - c["maturity"]
        add_el(
            f"id-{c['code']}",
            "Capability",
            f"{c['code']} - {c['name']}",
            f"Domaine: {c['domain']} | Importance: {c['importance']}/5 | Maturité: {c['maturity']}/5 | Écart: +{gap} | Owner: {c['owner']}"
        )

    # Business Processes (Business Layer)
    processes = [
        ("PROC-01", "P01 - Instruction des autorisations d'urbanisme"),
        ("PROC-02", "P02 - Délivrance Note de Renseignements (< 24h cible / 2 j. ouvrables RGC)"),
        ("PROC-03", "P03 - Planification urbaine (PA, SDAU, PDAR, PZ, CAUA)"),
        ("PROC-04", "P04 - Gestion foncière, cadastrale & topographique (BDU)"),
        ("PROC-05", "P05 - Suivi grands projets & infractions (Loi 66-12)"),
        ("PROC-06", "P06 - Gestion des réclamations & relation usagers"),
        ("PROC-07", "P07 - Support administratif, budget, marchés & RH"),
    ]
    for pid, pname in processes:
        add_el(f"id-{pid}", "BusinessProcess", pname)

    # Applications (As-Is Application Layer)
    for a in DATA["applications"]:
        add_el(
            f"id-{a['code']}",
            "ApplicationComponent",
            f"[As-Is] {a['hopex_name']} ({a['name']})",
            f"TIME: {a['time']} | 6R: {a['strategy_6r']} | Valeur: {a['val_metier']}/5 | Qualité: {a['qual_tech']}/5 | Risque: {a['risque']}/5 | Coût: {a['cost_kmad']} kMAD/an | Zone POS: {a['pos_zone_tobe']} | Preuve: {a['evidence_class']}"
        )

    # Target Structuring Building Blocks (To-Be Application Layer)
    tobe_blocks = [
        ("TOBE-ESB", "[To-Be] SOC_Integration_APIGW_ESB (Passerelle API & Bus d'échanges)"),
        ("TOBE-IAM", "[To-Be] SOC_Securite_IAM_SSO (Keycloak / OIDC / MFA)"),
        ("TOBE-MDM", "[To-Be] SIG_RefFoncier_BDU_Vecteur (Référentiel Foncier & Parcellaire Unique)"),
        ("TOBE-GED", "[To-Be] SUP_GED_SAE_Parapheur (GED NF Z42-013 & Signature Loi 43-20)"),
        ("TOBE-BI", "[To-Be] DEC_VeilleUrbaine_DWH_BI (Entrepôt DWH & Veille Imagerie 10 m)"),
        ("TOBE-ERP", "[To-Be] SUP_ERP_SIRH_Mutualise (ERP Budget, Marchés & SIRH Réseau)"),
    ]
    for tid, tname in tobe_blocks:
        add_el(f"id-{tid}", "ApplicationComponent", tname, "Proposition d'architecture cible (Scénario S2 — Horizon 2030)")

    # Data Objects
    data_objs = [
        ("DATA-01", "Dossier d'autorisation (ROKHAS / Instruction)"),
        ("DATA-02", "Parcelle & Titre Foncier (ID_Parcelle_BDU / Lambert Maroc / ANCFCC)"),
        ("DATA-03", "Document d'Urbanisme (PA Vecteur, SDAU, CAUA Sismique)"),
        ("DATA-04", "Note de Renseignement Urbanistique (PDF signé Loi 43-20 + QR)"),
        ("DATA-05", "Données Usagers & Identités (Registre CNDP Loi 09-08)"),
    ]
    for did, dname in data_objs:
        add_el(f"id-{did}", "DataObject", dname)

    # Technology Nodes
    tech_nodes = [
        ("TECH-01", "[As-Is] Serveurs On-Premise AUAH (Salle locale non normée, 0 PRA)"),
        ("TECH-02", "[To-Be] Cloud Souverain Mutualisé MATNUHPV (Qualifié DGSSI Loi 05-20)"),
        ("TECH-03", "[To-Be] Site PRA Distant Hors Zone Sismique (RTO <= 4h, RPO <= 1h)"),
    ]
    for tid, tname in tech_nodes:
        add_el(f"id-{tid}", "Node", tname)

    # Relationships (all valid ArchiMate 3.1 semantics)
    rels = ET.SubElement(model, f"{{{ns}}}relationships")
    rid = 1

    def add_rel(src, tgt, rtype, rname):
        nonlocal rid
        r = ET.SubElement(
            rels,
            f"{{{ns}}}relationship",
            {
                "identifier": f"id-rel-{rid:03d}",
                "source": src,
                "target": tgt,
                f"{{{xsi}}}type": rtype,
            },
        )
        rn = ET.SubElement(r, f"{{{ns}}}name", {"xml:lang": "fr"})
        rn.text = rname
        rid += 1

    # As-Is Application Flows (F01-F12)
    for fl in DATA["flows_as_is"]:
        add_rel(f"id-{fl['source']}", f"id-{fl['target']}", "Flow", f"{fl['code']}: {fl['object']} [{fl['mode']}]")

    # To-Be API Gateway Serving relationships
    for target_id in ["APP-01", "APP-02", "APP-04", "APP-07", "APP-08", "TOBE-MDM", "TOBE-GED", "TOBE-BI", "TOBE-ERP"]:
        add_rel("id-TOBE-ESB", f"id-{target_id}", "Serving", "Contrat API REST / OGC sécurisé (To-Be)")

    # IAM serving To-Be blocks
    for target_id in ["TOBE-ESB", "TOBE-MDM", "TOBE-GED", "TOBE-BI", "TOBE-ERP"]:
        add_rel("id-TOBE-IAM", f"id-{target_id}", "Serving", "Fédération SSO / MFA (OIDC)")

    # Capability realization by Business Processes
    cap_proc_links = [
        ("id-PROC-01", "id-CAP-03"),
        ("id-PROC-02", "id-CAP-04"),
        ("id-PROC-03", "id-CAP-01"),
        ("id-PROC-04", "id-CAP-02"),
        ("id-PROC-05", "id-CAP-05"),
        ("id-PROC-06", "id-CAP-06"),
        ("id-PROC-07", "id-CAP-09"),
    ]
    for src, tgt in cap_proc_links:
        add_rel(src, tgt, "Realization", "Réalise la capacité métier")

    # Technology serving To-Be applications
    for tgt in ["TOBE-ESB", "TOBE-IAM", "TOBE-MDM", "TOBE-GED", "TOBE-BI", "TOBE-ERP"]:
        add_rel("id-TECH-02", f"id-{tgt}", "Serving", "Hébergement Cloud Souverain DGSSI")
    add_rel("id-TECH-03", "id-TECH-02", "Serving", "Réplication PRA (RTO <= 4h / RPO <= 1h)")

    # Data access by key components
    add_rel("id-TOBE-MDM", "id-DATA-02", "Access", "Source maître parcellaire")
    add_rel("id-TOBE-MDM", "id-DATA-03", "Access", "Source maître PA & CAUA")
    add_rel("id-TOBE-GED", "id-DATA-04", "Access", "Archivage probant 10 ans")
    add_rel("id-TOBE-IAM", "id-DATA-05", "Access", "Gestion identités CNDP")

    # Views (2 explicit diagrams: As-Is and To-Be)
    views = ET.SubElement(model, f"{{{ns}}}views")
    diagrams = ET.SubElement(views, f"{{{ns}}}diagrams")

    def add_node(parent_view, node_id, el_ref, x, y, w, h):
        ET.SubElement(
            parent_view,
            f"{{{ns}}}node",
            {
                "identifier": node_id,
                "elementRef": el_ref,
                f"{{{xsi}}}type": "Element",
                "x": str(x),
                "y": str(y),
                "w": str(w),
                "h": str(h),
            },
        )

    # View 1: As-Is Applicative & Infrastructure
    view_asis = ET.SubElement(diagrams, f"{{{ns}}}view", {"identifier": "id-view-auah-asis", f"{{{xsi}}}type": "Diagram"})
    ET.SubElement(view_asis, f"{{{ns}}}name", {"xml:lang": "fr"}).text = "Vue 1 — Architecture Existante As-Is (Silos & Serveurs Locaux)"
    for idx, aid in enumerate(["APP-01", "APP-07", "APP-08"]):
        add_node(view_asis, f"id-vasis-nat-{idx}", f"id-{aid}", 60 + idx * 320, 30, 220, 60)
    for idx, aid in enumerate(["APP-02", "APP-03", "APP-04", "APP-05", "APP-06"]):
        add_node(view_asis, f"id-vasis-met-{idx}", f"id-{aid}", 30 + idx * 195, 135, 175, 65)
    for idx, aid in enumerate(["APP-09", "APP-10", "APP-11", "APP-12", "APP-13", "APP-14"]):
        add_node(view_asis, f"id-vasis-sup-{idx}", f"id-{aid}", 20 + idx * 165, 245, 150, 65)
    add_node(view_asis, "id-vasis-tech", "id-TECH-01", 40, 355, 940, 60)

    # View 2: To-Be 4-Layer Architecture
    view_tobe = ET.SubElement(diagrams, f"{{{ns}}}view", {"identifier": "id-view-auah-tobe", f"{{{xsi}}}type": "Diagram"})
    ET.SubElement(view_tobe, f"{{{ns}}}name", {"xml:lang": "fr"}).text = "Vue 2 — Architecture Cible To-Be 4 Couches (Scénario S2)"
    for idx, cap_id in enumerate(["id-CAP-10", "id-CAP-02", "id-CAP-03", "id-CAP-06", "id-CAP-08"]):
        add_node(view_tobe, f"id-vn-cap-{idx}", cap_id, 40 + idx * 200, 30, 180, 60)
    for idx, proc_id in enumerate(["id-PROC-01", "id-PROC-02", "id-PROC-03", "id-PROC-04", "id-PROC-06"]):
        add_node(view_tobe, f"id-vn-proc-{idx}", proc_id, 40 + idx * 200, 125, 180, 60)
    add_node(view_tobe, "id-vn-esb", "id-TOBE-ESB", 40, 220, 660, 55)
    add_node(view_tobe, "id-vn-iam", "id-TOBE-IAM", 720, 220, 300, 55)
    for idx, app_id in enumerate(["id-APP-01", "id-TOBE-MDM", "id-TOBE-GED", "id-TOBE-ERP", "id-TOBE-BI"]):
        add_node(view_tobe, f"id-vn-app-{idx}", app_id, 40 + idx * 200, 310, 180, 65)
    add_node(view_tobe, "id-vn-tech-1", "id-TECH-02", 40, 415, 640, 60)
    add_node(view_tobe, "id-vn-tech-2", "id-TECH-03", 710, 415, 310, 60)

    xml_str = minidom.parseString(ET.tostring(model, encoding="utf-8")).toprettyxml(indent="  ", encoding="utf-8")
    out_path = os.path.join(ARCHI_DIR, "AUAH_Urbanisation_SI_ArchiMate31.xml")
    with open(out_path, "wb") as f:
        f.write(xml_str)
    return out_path


def generate_bpmn_files():
    """Generate two standards-compliant BPMN 2.0 XML collaborations using separate External Pools
    and explicit Message Flows (bpmn:messageFlow) with clean BPMN-DI coordinates.
    """
    bpmn_as_is = """<?xml version="1.0" encoding="UTF-8"?>
<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL"
                  xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI"
                  xmlns:dc="http://www.omg.org/spec/DD/20100524/DC"
                  xmlns:di="http://www.omg.org/spec/DD/20100524/DI"
                  id="Defs_P01_Instruction_AsIs"
                  targetNamespace="http://auah.ma/gusi/bpmn">
  <bpmn:collaboration id="Collab_Instruction_AsIs">
    <bpmn:participant id="Part_Externe_ROKHAS" name="Demandeur / Architecte &amp; Plateforme Nationale ROKHAS (DGCT — Externe)"/>
    <bpmn:participant id="Part_AUAH" name="Agence Urbaine d'Al Hoceima (AUAH) — Processus P01 Instruction As-Is" processRef="Proc_Instruction_AsIs"/>
    <bpmn:messageFlow id="MsgFlow_Depot" name="Dépôt dossier rokhas.ma (sans API)" sourceRef="Part_Externe_ROKHAS" targetRef="Start_Reception"/>
    <bpmn:messageFlow id="MsgFlow_Notif" name="Notification avis sur rokhas.ma (Archives 6 mois)" sourceRef="End_Notif" targetRef="Part_Externe_ROKHAS"/>
  </bpmn:collaboration>
  <bpmn:process id="Proc_Instruction_AsIs" isExecutable="false">
    <bpmn:laneSet id="LaneSet_P01">
      <bpmn:lane id="Lane_Suivi" name="Bureau de Suivi (Rupture Manuelle)">
        <bpmn:flowNodeRef>Start_Reception</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>Task_ImpParaphe</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>Task_Ressaisie</bpmn:flowNodeRef>
      </bpmn:lane>
      <bpmn:lane id="Lane_Instruction" name="Service Instruction &amp; SIG (DGUR / DET)">
        <bpmn:flowNodeRef>Task_VerifSIG</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>Gw_Avis</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>Task_AvisFav</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>Task_AvisDefav</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>End_Notif</bpmn:flowNodeRef>
      </bpmn:lane>
    </bpmn:laneSet>
    <bpmn:startEvent id="Start_Reception" name="Réception dossier sur rokhas.ma">
      <bpmn:outgoing>Flow_1</bpmn:outgoing>
      <bpmn:messageEventDefinition id="MsgDef_Start_P01"/>
    </bpmn:startEvent>
    <bpmn:manualTask id="Task_ImpParaphe" name="Imprimer et parapher la fiche ROKHAS (Rupture papier)">
      <bpmn:incoming>Flow_1</bpmn:incoming>
      <bpmn:outgoing>Flow_2</bpmn:outgoing>
    </bpmn:manualTask>
    <bpmn:userTask id="Task_Ressaisie" name="Ressaisir manuellement le dossier dans le SI interne (APP-06)">
      <bpmn:incoming>Flow_2</bpmn:incoming>
      <bpmn:outgoing>Flow_3</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:userTask id="Task_VerifSIG" name="Vérifier emprise foncière, PA et CAUA sismique sous ArcGIS (sans lien ROKHAS)">
      <bpmn:incoming>Flow_3</bpmn:incoming>
      <bpmn:outgoing>Flow_4</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:exclusiveGateway id="Gw_Avis" name="Avis de la commission ?">
      <bpmn:incoming>Flow_4</bpmn:incoming>
      <bpmn:outgoing>Flow_Fav</bpmn:outgoing>
      <bpmn:outgoing>Flow_Defav</bpmn:outgoing>
    </bpmn:exclusiveGateway>
    <bpmn:userTask id="Task_AvisFav" name="Émettre Avis Favorable + Facturation manuelle (F09)">
      <bpmn:incoming>Flow_Fav</bpmn:incoming>
      <bpmn:outgoing>Flow_5</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:userTask id="Task_AvisDefav" name="Émettre Avis Défavorable (Non facturé : -203 kMAD/an)">
      <bpmn:incoming>Flow_Defav</bpmn:incoming>
      <bpmn:outgoing>Flow_6</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:endEvent id="End_Notif" name="Saisie décision sur rokhas.ma">
      <bpmn:incoming>Flow_5</bpmn:incoming>
      <bpmn:incoming>Flow_6</bpmn:incoming>
      <bpmn:messageEventDefinition id="MsgDef_End_P01"/>
    </bpmn:endEvent>
    <bpmn:sequenceFlow id="Flow_1" sourceRef="Start_Reception" targetRef="Task_ImpParaphe"/>
    <bpmn:sequenceFlow id="Flow_2" sourceRef="Task_ImpParaphe" targetRef="Task_Ressaisie"/>
    <bpmn:sequenceFlow id="Flow_3" sourceRef="Task_Ressaisie" targetRef="Task_VerifSIG"/>
    <bpmn:sequenceFlow id="Flow_4" sourceRef="Task_VerifSIG" targetRef="Gw_Avis"/>
    <bpmn:sequenceFlow id="Flow_Fav" name="Favorable" sourceRef="Gw_Avis" targetRef="Task_AvisFav"/>
    <bpmn:sequenceFlow id="Flow_Defav" name="Défavorable" sourceRef="Gw_Avis" targetRef="Task_AvisDefav"/>
    <bpmn:sequenceFlow id="Flow_5" sourceRef="Task_AvisFav" targetRef="End_Notif"/>
    <bpmn:sequenceFlow id="Flow_6" sourceRef="Task_AvisDefav" targetRef="End_Notif"/>
  </bpmn:process>
  <bpmndi:BPMNDiagram id="BPMNDiagram_P01">
    <bpmndi:BPMNPlane id="BPMNPlane_P01" bpmnElement="Collab_Instruction_AsIs">
      <bpmndi:BPMNShape id="Shape_Part_Externe_ROKHAS" bpmnElement="Part_Externe_ROKHAS" isHorizontal="true">
        <dc:Bounds x="120" y="40" width="1080" height="75"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Part_AUAH" bpmnElement="Part_AUAH" isHorizontal="true">
        <dc:Bounds x="120" y="160" width="1080" height="390"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Lane_Suivi" bpmnElement="Lane_Suivi" isHorizontal="true">
        <dc:Bounds x="150" y="160" width="1050" height="145"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Lane_Instruction" bpmnElement="Lane_Instruction" isHorizontal="true">
        <dc:Bounds x="150" y="305" width="1050" height="245"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Start_Reception" bpmnElement="Start_Reception">
        <dc:Bounds x="202" y="214" width="36" height="36"/>
        <bpmndi:BPMNLabel><dc:Bounds x="172" y="256" width="96" height="28"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_ImpParaphe" bpmnElement="Task_ImpParaphe">
        <dc:Bounds x="300" y="192" width="160" height="80"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_Ressaisie" bpmnElement="Task_Ressaisie">
        <dc:Bounds x="515" y="192" width="165" height="80"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_VerifSIG" bpmnElement="Task_VerifSIG">
        <dc:Bounds x="515" y="385" width="165" height="84"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Gw_Avis" bpmnElement="Gw_Avis" isMarkerVisible="true">
        <dc:Bounds x="735" y="402" width="50" height="50"/>
        <bpmndi:BPMNLabel><dc:Bounds x="714" y="458" width="92" height="28"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_AvisFav" bpmnElement="Task_AvisFav">
        <dc:Bounds x="850" y="330" width="165" height="75"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_AvisDefav" bpmnElement="Task_AvisDefav">
        <dc:Bounds x="850" y="445" width="165" height="75"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_End_Notif" bpmnElement="End_Notif">
        <dc:Bounds x="1095" y="409" width="36" height="36"/>
        <bpmndi:BPMNLabel><dc:Bounds x="1062" y="452" width="104" height="30"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNEdge id="Edge_MsgFlow_Depot" bpmnElement="MsgFlow_Depot">
        <di:waypoint x="220" y="115"/>
        <di:waypoint x="220" y="214"/>
        <bpmndi:BPMNLabel><dc:Bounds x="230" y="124" width="180" height="24"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_MsgFlow_Notif" bpmnElement="MsgFlow_Notif">
        <di:waypoint x="1113" y="409"/>
        <di:waypoint x="1113" y="115"/>
        <bpmndi:BPMNLabel><dc:Bounds x="915" y="124" width="190" height="26"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_Flow_1" bpmnElement="Flow_1">
        <di:waypoint x="238" y="232"/>
        <di:waypoint x="300" y="232"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_Flow_2" bpmnElement="Flow_2">
        <di:waypoint x="460" y="232"/>
        <di:waypoint x="515" y="232"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_Flow_3" bpmnElement="Flow_3">
        <di:waypoint x="597" y="272"/>
        <di:waypoint x="597" y="385"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_Flow_4" bpmnElement="Flow_4">
        <di:waypoint x="680" y="427"/>
        <di:waypoint x="735" y="427"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_Flow_Fav" bpmnElement="Flow_Fav">
        <di:waypoint x="760" y="402"/>
        <di:waypoint x="760" y="367"/>
        <di:waypoint x="850" y="367"/>
        <bpmndi:BPMNLabel><dc:Bounds x="772" y="348" width="60" height="14"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_Flow_Defav" bpmnElement="Flow_Defav">
        <di:waypoint x="760" y="452"/>
        <di:waypoint x="760" y="482"/>
        <di:waypoint x="850" y="482"/>
        <bpmndi:BPMNLabel><dc:Bounds x="768" y="486" width="70" height="14"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_Flow_5" bpmnElement="Flow_5">
        <di:waypoint x="1015" y="367"/>
        <di:waypoint x="1055" y="367"/>
        <di:waypoint x="1055" y="427"/>
        <di:waypoint x="1095" y="427"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_Flow_6" bpmnElement="Flow_6">
        <di:waypoint x="1015" y="482"/>
        <di:waypoint x="1055" y="482"/>
        <di:waypoint x="1055" y="427"/>
        <di:waypoint x="1095" y="427"/>
      </bpmndi:BPMNEdge>
    </bpmndi:BPMNPlane>
  </bpmndi:BPMNDiagram>
</bpmn:definitions>
"""

    bpmn_to_be = """<?xml version="1.0" encoding="UTF-8"?>
<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL"
                  xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI"
                  xmlns:dc="http://www.omg.org/spec/DD/20100524/DC"
                  xmlns:di="http://www.omg.org/spec/DD/20100524/DI"
                  id="Defs_P02_NoteRenseignement_ToBe"
                  targetNamespace="http://auah.ma/gusi/bpmn">
  <bpmn:collaboration id="Collab_NR_ToBe">
    <bpmn:participant id="Part_Usager_NR" name="Usager / Architecte / Notaire (Portail E-Services auah.ma — Externe)"/>
    <bpmn:participant id="Part_AUAH_NR" name="AUAH — Processus P02 Note de Renseignement Urbanistique (To-Be &lt; 24h cible / 2 j. ouvrables RGC)" processRef="Proc_NR_ToBe"/>
    <bpmn:messageFlow id="MsgFlow_DemandeNR" name="Demande NR + localisation WebSIG" sourceRef="Part_Usager_NR" targetRef="Start_NR"/>
    <bpmn:messageFlow id="MsgFlow_LivraisonNR" name="PDF signé Loi 43-20 + QR-Code (&lt; 24h)" sourceRef="End_NR" targetRef="Part_Usager_NR"/>
  </bpmn:collaboration>
  <bpmn:process id="Proc_NR_ToBe" isExecutable="false">
    <bpmn:laneSet id="LaneSet_NR">
      <bpmn:lane id="Lane_SI" name="Socle API Gateway / Référentiel Foncier BDU / GED">
        <bpmn:flowNodeRef>Start_NR</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>Task_AuthPay</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>Task_SpatialQuery</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>Task_GenPDF</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>End_NR</bpmn:flowNodeRef>
      </bpmn:lane>
      <bpmn:lane id="Lane_Topo" name="Service Topographie (Contrôle &amp; Signature Loi 43-20)">
        <bpmn:flowNodeRef>Task_ValidSign</bpmn:flowNodeRef>
      </bpmn:lane>
    </bpmn:laneSet>
    <bpmn:startEvent id="Start_NR" name="Réception demande NR">
      <bpmn:outgoing>FNR_1</bpmn:outgoing>
      <bpmn:messageEventDefinition id="MsgDef_Start_P02"/>
    </bpmn:startEvent>
    <bpmn:serviceTask id="Task_AuthPay" name="Authentification SSO &amp; Paiement en ligne (TPE/CMI)">
      <bpmn:incoming>FNR_1</bpmn:incoming>
      <bpmn:outgoing>FNR_2</bpmn:outgoing>
    </bpmn:serviceTask>
    <bpmn:serviceTask id="Task_SpatialQuery" name="Intersection spatiale automatique BDU Vecteur + CAUA + ANCFCC">
      <bpmn:incoming>FNR_2</bpmn:incoming>
      <bpmn:outgoing>FNR_3</bpmn:outgoing>
    </bpmn:serviceTask>
    <bpmn:userTask id="Task_ValidSign" name="Contrôle conformité PA/CAUA &amp; Signature électronique (Loi 43-20)">
      <bpmn:incoming>FNR_3</bpmn:incoming>
      <bpmn:outgoing>FNR_4</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:serviceTask id="Task_GenPDF" name="Génération PDF sécurisé (QR-Code) + Archivage GED (10 ans)">
      <bpmn:incoming>FNR_4</bpmn:incoming>
      <bpmn:outgoing>FNR_5</bpmn:outgoing>
    </bpmn:serviceTask>
    <bpmn:endEvent id="End_NR" name="Mise à disposition NR (&lt; 24h)">
      <bpmn:incoming>FNR_5</bpmn:incoming>
      <bpmn:messageEventDefinition id="MsgDef_End_P02"/>
    </bpmn:endEvent>
    <bpmn:sequenceFlow id="FNR_1" sourceRef="Start_NR" targetRef="Task_AuthPay"/>
    <bpmn:sequenceFlow id="FNR_2" sourceRef="Task_AuthPay" targetRef="Task_SpatialQuery"/>
    <bpmn:sequenceFlow id="FNR_3" sourceRef="Task_SpatialQuery" targetRef="Task_ValidSign"/>
    <bpmn:sequenceFlow id="FNR_4" sourceRef="Task_ValidSign" targetRef="Task_GenPDF"/>
    <bpmn:sequenceFlow id="FNR_5" sourceRef="Task_GenPDF" targetRef="End_NR"/>
  </bpmn:process>
  <bpmndi:BPMNDiagram id="BPMNDiagram_P02">
    <bpmndi:BPMNPlane id="BPMNPlane_P02" bpmnElement="Collab_NR_ToBe">
      <bpmndi:BPMNShape id="Shape_Part_Usager_NR" bpmnElement="Part_Usager_NR" isHorizontal="true">
        <dc:Bounds x="120" y="40" width="990" height="75"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Part_AUAH_NR" bpmnElement="Part_AUAH_NR" isHorizontal="true">
        <dc:Bounds x="120" y="160" width="990" height="310"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Lane_SI" bpmnElement="Lane_SI" isHorizontal="true">
        <dc:Bounds x="150" y="160" width="960" height="165"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Lane_Topo" bpmnElement="Lane_Topo" isHorizontal="true">
        <dc:Bounds x="150" y="325" width="960" height="145"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Start_NR" bpmnElement="Start_NR">
        <dc:Bounds x="202" y="224" width="36" height="36"/>
        <bpmndi:BPMNLabel><dc:Bounds x="174" y="266" width="92" height="28"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_AuthPay" bpmnElement="Task_AuthPay">
        <dc:Bounds x="295" y="202" width="160" height="80"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_SpatialQuery" bpmnElement="Task_SpatialQuery">
        <dc:Bounds x="505" y="202" width="175" height="80"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_ValidSign" bpmnElement="Task_ValidSign">
        <dc:Bounds x="508" y="355" width="170" height="80"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_GenPDF" bpmnElement="Task_GenPDF">
        <dc:Bounds x="745" y="202" width="175" height="80"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_End_NR" bpmnElement="End_NR">
        <dc:Bounds x="995" y="224" width="36" height="36"/>
        <bpmndi:BPMNLabel><dc:Bounds x="960" y="266" width="108" height="28"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNEdge id="Edge_MsgFlow_DemandeNR" bpmnElement="MsgFlow_DemandeNR">
        <di:waypoint x="220" y="115"/>
        <di:waypoint x="220" y="224"/>
        <bpmndi:BPMNLabel><dc:Bounds x="230" y="124" width="175" height="26"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_MsgFlow_LivraisonNR" bpmnElement="MsgFlow_LivraisonNR">
        <di:waypoint x="1013" y="224"/>
        <di:waypoint x="1013" y="115"/>
        <bpmndi:BPMNLabel><dc:Bounds x="820" y="124" width="185" height="26"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_FNR_1" bpmnElement="FNR_1">
        <di:waypoint x="238" y="242"/>
        <di:waypoint x="295" y="242"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_FNR_2" bpmnElement="FNR_2">
        <di:waypoint x="455" y="242"/>
        <di:waypoint x="505" y="242"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_FNR_3" bpmnElement="FNR_3">
        <di:waypoint x="592" y="282"/>
        <di:waypoint x="592" y="355"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_FNR_4" bpmnElement="FNR_4">
        <di:waypoint x="678" y="395"/>
        <di:waypoint x="832" y="395"/>
        <di:waypoint x="832" y="282"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_FNR_5" bpmnElement="FNR_5">
        <di:waypoint x="920" y="242"/>
        <di:waypoint x="995" y="242"/>
      </bpmndi:BPMNEdge>
    </bpmndi:BPMNPlane>
  </bpmndi:BPMNDiagram>
</bpmn:definitions>
"""
    p1 = os.path.join(BPMN_DIR, "P01_Instruction_Autorisations_AsIs.bpmn")
    p2 = os.path.join(BPMN_DIR, "P02_Note_Renseignement_ToBe.bpmn")
    with open(p1, "w", encoding="utf-8") as f:
        f.write(bpmn_as_is)
    with open(p2, "w", encoding="utf-8") as f:
        f.write(bpmn_to_be)
    return p1, p2


if __name__ == "__main__":
    generate_csvs()
    archi = generate_archimate_xml()
    b1, b2 = generate_bpmn_files()
    print("Generated upgraded MEGA HOPEX kit:")
    print(" - CSVs:", sorted(os.listdir(CSV_DIR)))
    print(" - ArchiMate XML:", archi)
    print(" - BPMN 2.0 XMLs:", b1, b2)
