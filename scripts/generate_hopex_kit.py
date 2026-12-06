"""Generate MEGA HOPEX importable kit (CSVs, ArchiMate 3.1 Open Exchange XML, BPMN 2.0 XMLs)
from data/auah_gusi_data.json.
"""
import csv
import json
import os
import xml.etree.ElementTree as ET
from xml.dom import minidom

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(ROOT, "data", "auah_gusi_data.json")
HOPEX_DIR = os.path.join(ROOT, "hopex")
CSV_DIR = os.path.join(HOPEX_DIR, "csv")
ARCHI_DIR = os.path.join(HOPEX_DIR, "archimate")
BPMN_DIR = os.path.join(HOPEX_DIR, "bpmn")

for d in (CSV_DIR, ARCHI_DIR, BPMN_DIR):
    os.makedirs(d, exist_ok=True)

with open(DATA_PATH, "r", encoding="utf-8") as f:
    DATA = json.load(f)


def write_csv(filename, headers, rows):
    path = os.path.join(CSV_DIR, filename)
    # UTF-8 with BOM for clean French accent opening in Excel & MEGA HOPEX import
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(headers)
        w.writerows(rows)
    return path


def generate_csvs():
    # 1. Applications Portfolio + TIME + 6R
    app_headers = [
        "Code", "Nom_HOPEX", "Nom_Application", "Famille", "Fonction", "Utilisateurs",
        "Origine_Editeur", "Technologie", "Hebergement", "Criticite", "Statut_Preuve",
        "Cout_Annuel_kMAD", "RTO_Heures", "Valeur_Metier_1_5", "Qualite_Tech_1_5",
        "Risque_1_5", "Classement_TIME", "Strategie_6R", "Justification_6R",
        "Zone_POS_ToBe", "Quartier_POS_ToBe"
    ]
    app_rows = [
        [
            a["code"], a["hopex_name"], a["name"], a["family"], a["function"], a["users"],
            a["origin"], a["tech"], a["hosting"], a["criticality"], a["status_evidence"],
            a["cost_kmad"], a["rto_h"], a["val_metier"], a["qual_tech"],
            a["risque"], a["time"], a["strategy_6r"], a["strategy_detail"],
            a["pos_zone_tobe"], a["pos_quartier_tobe"]
        ]
        for a in DATA["applications"]
    ]
    write_csv("01_applications_portfolio_TIME_6R.csv", app_headers, app_rows)

    # 2. Flows As-Is
    app_map = {a["code"]: a["hopex_name"] for a in DATA["applications"]}
    flow_headers = ["Code_Flux", "Source_Code", "Source_HOPEX", "Cible_Code", "Cible_HOPEX", "Objet_Echange", "Mode_Actuel", "Frequence", "Anomalie_Regle_Violee", "Mode_Cible_ToBe"]
    flow_rows = [
        [
            fl["code"], fl["source"], app_map[fl["source"]], fl["target"], app_map[fl["target"]],
            fl["object"], fl["mode"], fl["freq"], fl["violation"], "API REST / Bus ESB (JSON/GeoJSON)"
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

    # 4. Lots & Roadmap SDSI
    lot_headers = ["Code_Lot", "Intitule", "Vague", "Periode", "Cout_CAPEX_kMAD", "Valeur_1_5", "Risque_1_5", "Dependances", "Responsable"]
    lot_rows = [
        [l["code"], l["name"], l["wave"], l["year"], l["cost_kmad"], l["value"], l["risk"], ", ".join(l["deps"]) or "Aucune", l["owner"]]
        for l in DATA["lots"]
    ]
    write_csv("04_lots_projets_roadmap_SDSI.csv", lot_headers, lot_rows)

    # 5. KPIs Governance
    kpi_headers = ["Code", "Indicateur", "Axe", "Valeur_Depart_AsIs", "Cible_ToBe", "Frequence", "Responsable"]
    kpi_rows = [
        [k["code"], k["name"], k["axis"], k["as_is"], k["target"], k["freq"], k["owner"]]
        for k in DATA["kpis"]
    ]
    write_csv("05_indicateurs_gouvernance_KPI.csv", kpi_headers, kpi_rows)


def generate_archimate_xml():
    """Generate a valid ArchiMate 3.1 Open Exchange Format XML importable in MEGA HOPEX & Archi."""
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
    name.text = "AUAH — Urbanisation SI et Schéma Directeur (MEGA HOPEX Import)"

    elements = ET.SubElement(model, f"{{{ns}}}elements")

    def add_el(el_id, el_type, el_name, doc=""):
        el = ET.SubElement(elements, f"{{{ns}}}element", {"identifier": el_id, f"{{{xsi}}}type": el_type})
        n = ET.SubElement(el, f"{{{ns}}}name", {"xml:lang": "fr"})
        n.text = el_name
        if doc:
            d = ET.SubElement(el, f"{{{ns}}}documentation", {"xml:lang": "fr"})
            d.text = doc

    # Capabilities (Strategy Layer)
    for c in DATA["capabilities"]:
        add_el(f"id-{c['code']}", "Capability", f"{c['code']} - {c['name']}", f"Domaine: {c['domain']} | Importance: {c['importance']}/5 | Maturité: {c['maturity']}/5 | Owner: {c['owner']}")

    # Business Processes (Business Layer)
    processes = [
        ("PROC-01", "P01 - Instruction des autorisations d'urbanisme"),
        ("PROC-02", "P02 - Délivrance Note de Renseignements (<48h)"),
        ("PROC-03", "P03 - Planification urbaine (PA, SDAU, PDAR, PZ)"),
        ("PROC-04", "P04 - Gestion foncière, cadastrale & topographique"),
        ("PROC-05", "P05 - Suivi grands projets & infractions (Loi 66-12)"),
        ("PROC-06", "P06 - Gestion des réclamations & relation usagers"),
        ("PROC-07", "P07 - Support administratif, budget, marchés & RH"),
    ]
    for pid, pname in processes:
        add_el(f"id-{pid}", "BusinessProcess", pname)

    # Applications (Application Layer)
    for a in DATA["applications"]:
        add_el(
            f"id-{a['code']}",
            "ApplicationComponent",
            f"{a['hopex_name']} ({a['name']})",
            f"TIME: {a['time']} | 6R: {a['strategy_6r']} | Valeur: {a['val_metier']}/5 | Qualité: {a['qual_tech']}/5 | Coût: {a['cost_kmad']} kMAD/an | Zone POS: {a['pos_zone_tobe']}",
        )

    # Target Structuring Building Blocks (To-Be)
    tobe_blocks = [
        ("TOBE-ESB", "SOC_Integration_APIGW_ESB (Plateforme API & Bus d'échanges)"),
        ("TOBE-IAM", "SOC_Securite_IAM_SSO (Keycloak / MFA / Annuaire unifié)"),
        ("TOBE-MDM", "SIG_RefFoncier_BDU_Vecteur (Référentiel Foncier & Parcellaire Unique)"),
        ("TOBE-GED", "SUP_GED_SAE_Parapheur (GED Normée & Signature Loi 43-20)"),
        ("TOBE-BI", "DEC_VeilleUrbaine_DWH_BI (Entrepôt de Données & Tableaux de Bord)"),
    ]
    for tid, tname in tobe_blocks:
        add_el(f"id-{tid}", "ApplicationComponent", tname, "Brique structurante de l'architecture cible To-Be")

    # Data Objects
    data_objs = [
        ("DATA-01", "Dossier d'autorisation (ROKHAS / Instruction)"),
        ("DATA-02", "Parcelle & Titre Foncier (Lambert Maroc / ANCFCC)"),
        ("DATA-03", "Document d'Urbanisme (PA, SDAU, CAUA Vecteur)"),
        ("DATA-04", "Note de Renseignement Urbanistique (PDF signé)"),
        ("DATA-05", "Données Usagers & Identités (Loi 09-08 CNDP)"),
    ]
    for did, dname in data_objs:
        add_el(f"id-{did}", "DataObject", dname)

    # Technology Nodes
    tech_nodes = [
        ("TECH-01", "As-Is : Serveurs On-Premise AUAH (Salle non normée)"),
        ("TECH-02", "To-Be : Cloud Souverain Mutualisé MATNUHPV (Conforme DGSSI Loi 05-20)"),
        ("TECH-03", "To-Be : Site PRA & Sauvegarde Externalisée (RTO <= 4h, RPO <= 1h)"),
    ]
    for tid, tname in tech_nodes:
        add_el(f"id-{tid}", "Node", tname)

    # Relationships
    rels = ET.SubElement(model, f"{{{ns}}}relationships")
    rid = 1
    for fl in DATA["flows_as_is"]:
        r = ET.SubElement(
            rels,
            f"{{{ns}}}relationship",
            {
                "identifier": f"id-rel-{rid:03d}",
                "source": f"id-{fl['source']}",
                "target": f"id-{fl['target']}",
                f"{{{xsi}}}type": "Flow",
            },
        )
        rn = ET.SubElement(r, f"{{{ns}}}name", {"xml:lang": "fr"})
        rn.text = f"{fl['code']}: {fl['object']} [{fl['mode']}]"
        rid += 1

    # Link To-Be blocks to API Gateway
    for target_id in ["APP-01", "APP-02", "APP-04", "APP-07", "APP-08", "TOBE-MDM", "TOBE-GED", "TOBE-BI"]:
        r = ET.SubElement(
            rels,
            f"{{{ns}}}relationship",
            {
                "identifier": f"id-rel-{rid:03d}",
                "source": "id-TOBE-ESB",
                "target": f"id-{target_id}",
                f"{{{xsi}}}type": "Serving",
            },
        )
        rn = ET.SubElement(r, f"{{{ns}}}name", {"xml:lang": "fr"})
        rn.text = "Interface API REST sécurisée (To-Be)"
        rid += 1

    # Add a pre-built ArchiMate 3.1 View so Archi / MEGA HOPEX renders a layered diagram on import
    views = ET.SubElement(model, f"{{{ns}}}views")
    diagrams = ET.SubElement(views, f"{{{ns}}}diagrams")
    view = ET.SubElement(diagrams, f"{{{ns}}}view", {"identifier": "id-view-auah-tobe", f"{{{xsi}}}type": "Diagram"})
    vn = ET.SubElement(view, f"{{{ns}}}name", {"xml:lang": "fr"})
    vn.text = "AUAH — Architecture Cible 4 Couches (Stratégie, Métier, Applicatif, Technique)"

    def add_node(node_id, el_ref, x, y, w, h):
        ET.SubElement(
            view,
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

    # Row 1: Strategy Capabilities (top 5 critical)
    for idx, cap_id in enumerate(["id-CAP-10", "id-CAP-02", "id-CAP-03", "id-CAP-06", "id-CAP-08"]):
        add_node(f"id-vn-cap-{idx}", cap_id, 40 + idx * 200, 30, 180, 60)
    # Row 2: Business Processes
    for idx, proc_id in enumerate(["id-PROC-01", "id-PROC-02", "id-PROC-03", "id-PROC-04", "id-PROC-06"]):
        add_node(f"id-vn-proc-{idx}", proc_id, 40 + idx * 200, 130, 180, 60)
    # Row 3: API Gateway / ESB Bus
    add_node("id-vn-esb", "id-TOBE-ESB", 40, 230, 980, 55)
    # Row 4: Core Applications & To-Be Blocks
    for idx, app_id in enumerate(["id-APP-01", "id-APP-02", "id-TOBE-MDM", "id-TOBE-GED", "id-TOBE-BI"]):
        add_node(f"id-vn-app-{idx}", app_id, 40 + idx * 200, 325, 180, 65)
    # Row 5: Technology Sovereign Cloud & PRA
    add_node("id-vn-tech-1", "id-TECH-02", 40, 430, 640, 60)
    add_node("id-vn-tech-2", "id-TECH-03", 710, 430, 310, 60)

    xml_str = minidom.parseString(ET.tostring(model, encoding="utf-8")).toprettyxml(indent="  ", encoding="utf-8")
    out_path = os.path.join(ARCHI_DIR, "AUAH_Urbanisation_SI_ArchiMate31.xml")
    with open(out_path, "wb") as f:
        f.write(xml_str)
    return out_path


def generate_bpmn_files():
    """Generate two valid BPMN 2.0 XML files directly importable into MEGA HOPEX BPA / Bizagi / Camunda."""
    bpmn_as_is = """<?xml version="1.0" encoding="UTF-8"?>
<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL"
                  xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI"
                  xmlns:dc="http://www.omg.org/spec/DD/20100524/DC"
                  xmlns:di="http://www.omg.org/spec/DD/20100524/DI"
                  id="Defs_P01_Instruction_AsIs"
                  targetNamespace="http://auah.ma/gusi/bpmn">
  <bpmn:collaboration id="Collab_Instruction_AsIs">
    <bpmn:participant id="Part_AUAH" name="AUAH — Processus Instruction des Autorisations (As-Is avec rupture ROKHAS)" processRef="Proc_Instruction_AsIs"/>
  </bpmn:collaboration>
  <bpmn:process id="Proc_Instruction_AsIs" isExecutable="false">
    <bpmn:laneSet id="LaneSet_1">
      <bpmn:lane id="Lane_Usager" name="Demandeur / Architecte (ROKHAS)">
        <bpmn:flowNodeRef>Start_Depot</bpmn:flowNodeRef>
      </bpmn:lane>
      <bpmn:lane id="Lane_Suivi" name="Bureau de Suivi (Rupture Manuelle)">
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
    <bpmn:startEvent id="Start_Depot" name="Dépôt dossier sur rokhas.ma">
      <bpmn:outgoing>Flow_1</bpmn:outgoing>
    </bpmn:startEvent>
    <bpmn:manualTask id="Task_ImpParaphe" name="Imprimer et parapher la fiche ROKHAS (Rupture papier)">
      <bpmn:incoming>Flow_1</bpmn:incoming>
      <bpmn:outgoing>Flow_2</bpmn:outgoing>
    </bpmn:manualTask>
    <bpmn:userTask id="Task_Ressaisie" name="Ressaisir manuellement le dossier dans le SI interne AUAH">
      <bpmn:incoming>Flow_2</bpmn:incoming>
      <bpmn:outgoing>Flow_3</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:userTask id="Task_VerifSIG" name="Vérifier emprise foncière et règlement PA dans ArcGIS (sans lien ROKHAS)">
      <bpmn:incoming>Flow_3</bpmn:incoming>
      <bpmn:outgoing>Flow_4</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:exclusiveGateway id="Gw_Avis" name="Avis de la commission ?">
      <bpmn:incoming>Flow_4</bpmn:incoming>
      <bpmn:outgoing>Flow_Fav</bpmn:outgoing>
      <bpmn:outgoing>Flow_Defav</bpmn:outgoing>
    </bpmn:exclusiveGateway>
    <bpmn:userTask id="Task_AvisFav" name="Émettre Avis Favorable + Facturation manuelle">
      <bpmn:incoming>Flow_Fav</bpmn:incoming>
      <bpmn:outgoing>Flow_5</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:userTask id="Task_AvisDefav" name="Émettre Avis Défavorable (Non facturé, perte CA)">
      <bpmn:incoming>Flow_Defav</bpmn:incoming>
      <bpmn:outgoing>Flow_6</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:endEvent id="End_Notif" name="Notification sur rokhas.ma (Archives limitées à 6 mois)">
      <bpmn:incoming>Flow_5</bpmn:incoming>
      <bpmn:incoming>Flow_6</bpmn:incoming>
    </bpmn:endEvent>
    <bpmn:sequenceFlow id="Flow_1" sourceRef="Start_Depot" targetRef="Task_ImpParaphe"/>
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
      <bpmndi:BPMNShape id="Shape_Part_AUAH" bpmnElement="Part_AUAH" isHorizontal="true">
        <dc:Bounds x="120" y="60" width="1060" height="470"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Lane_Usager" bpmnElement="Lane_Usager" isHorizontal="true">
        <dc:Bounds x="150" y="60" width="1030" height="120"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Lane_Suivi" bpmnElement="Lane_Suivi" isHorizontal="true">
        <dc:Bounds x="150" y="180" width="1030" height="130"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Lane_Instruction" bpmnElement="Lane_Instruction" isHorizontal="true">
        <dc:Bounds x="150" y="310" width="1030" height="220"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Start_Depot" bpmnElement="Start_Depot">
        <dc:Bounds x="212" y="102" width="36" height="36"/>
        <bpmndi:BPMNLabel><dc:Bounds x="180" y="142" width="100" height="28"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_ImpParaphe" bpmnElement="Task_ImpParaphe">
        <dc:Bounds x="310" y="205" width="150" height="80"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_Ressaisie" bpmnElement="Task_Ressaisie">
        <dc:Bounds x="510" y="205" width="150" height="80"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_VerifSIG" bpmnElement="Task_VerifSIG">
        <dc:Bounds x="510" y="375" width="160" height="80"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Gw_Avis" bpmnElement="Gw_Avis" isMarkerVisible="true">
        <dc:Bounds x="725" y="390" width="50" height="50"/>
        <bpmndi:BPMNLabel><dc:Bounds x="705" y="446" width="90" height="28"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_AvisFav" bpmnElement="Task_AvisFav">
        <dc:Bounds x="840" y="325" width="160" height="75"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_AvisDefav" bpmnElement="Task_AvisDefav">
        <dc:Bounds x="840" y="435" width="160" height="75"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_End_Notif" bpmnElement="End_Notif">
        <dc:Bounds x="1082" y="397" width="36" height="36"/>
        <bpmndi:BPMNLabel><dc:Bounds x="1040" y="438" width="120" height="40"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNEdge id="Edge_Flow_1" bpmnElement="Flow_1">
        <di:waypoint x="248" y="120"/>
        <di:waypoint x="278" y="120"/>
        <di:waypoint x="278" y="245"/>
        <di:waypoint x="310" y="245"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_Flow_2" bpmnElement="Flow_2">
        <di:waypoint x="460" y="245"/>
        <di:waypoint x="510" y="245"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_Flow_3" bpmnElement="Flow_3">
        <di:waypoint x="585" y="285"/>
        <di:waypoint x="585" y="375"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_Flow_4" bpmnElement="Flow_4">
        <di:waypoint x="670" y="415"/>
        <di:waypoint x="725" y="415"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_Flow_Fav" bpmnElement="Flow_Fav">
        <di:waypoint x="750" y="390"/>
        <di:waypoint x="750" y="362"/>
        <di:waypoint x="840" y="362"/>
        <bpmndi:BPMNLabel><dc:Bounds x="760" y="344" width="60" height="14"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_Flow_Defav" bpmnElement="Flow_Defav">
        <di:waypoint x="750" y="440"/>
        <di:waypoint x="750" y="472"/>
        <di:waypoint x="840" y="472"/>
        <bpmndi:BPMNLabel><dc:Bounds x="755" y="476" width="70" height="14"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_Flow_5" bpmnElement="Flow_5">
        <di:waypoint x="1000" y="362"/>
        <di:waypoint x="1040" y="362"/>
        <di:waypoint x="1040" y="415"/>
        <di:waypoint x="1082" y="415"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_Flow_6" bpmnElement="Flow_6">
        <di:waypoint x="1000" y="472"/>
        <di:waypoint x="1040" y="472"/>
        <di:waypoint x="1040" y="415"/>
        <di:waypoint x="1082" y="415"/>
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
    <bpmn:participant id="Part_NR_ToBe" name="AUAH — Processus Note de Renseignement Urbanistique (To-Be Automatisé &lt; 48h)" processRef="Proc_NR_ToBe"/>
  </bpmn:collaboration>
  <bpmn:process id="Proc_NR_ToBe" isExecutable="false">
    <bpmn:laneSet id="LaneSet_NR">
      <bpmn:lane id="Lane_Citoyen" name="Usager / Architecte / Notaire (Portail E-Services)">
        <bpmn:flowNodeRef>Start_NR</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>End_NR</bpmn:flowNodeRef>
      </bpmn:lane>
      <bpmn:lane id="Lane_SI" name="Plateforme API / Référentiel Foncier BDU / GED">
        <bpmn:flowNodeRef>Task_AuthPay</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>Task_SpatialQuery</bpmn:flowNodeRef>
        <bpmn:flowNodeRef>Task_GenPDF</bpmn:flowNodeRef>
      </bpmn:lane>
      <bpmn:lane id="Lane_Topo" name="Service Topographie (Validation &amp; Signature Loi 43-20)">
        <bpmn:flowNodeRef>Task_ValidSign</bpmn:flowNodeRef>
      </bpmn:lane>
    </bpmn:laneSet>
    <bpmn:startEvent id="Start_NR" name="Demande NR &amp; localisation parcelle sur WebSIG">
      <bpmn:outgoing>FNR_1</bpmn:outgoing>
    </bpmn:startEvent>
    <bpmn:serviceTask id="Task_AuthPay" name="Authentification SSO &amp; Paiement en ligne (TPE/CMI)">
      <bpmn:incoming>FNR_1</bpmn:incoming>
      <bpmn:outgoing>FNR_2</bpmn:outgoing>
    </bpmn:serviceTask>
    <bpmn:serviceTask id="Task_SpatialQuery" name="Intersection spatiale automatique BDU Vecteur + Cadastre ANCFCC">
      <bpmn:incoming>FNR_2</bpmn:incoming>
      <bpmn:outgoing>FNR_3</bpmn:outgoing>
    </bpmn:serviceTask>
    <bpmn:userTask id="Task_ValidSign" name="Contrôle conformité PA/CAUA &amp; Signature électronique (Loi 43-20)">
      <bpmn:incoming>FNR_3</bpmn:incoming>
      <bpmn:outgoing>FNR_4</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:serviceTask id="Task_GenPDF" name="Génération PDF sécurisé (QR Code) + Archivage GED (10 ans)">
      <bpmn:incoming>FNR_4</bpmn:incoming>
      <bpmn:outgoing>FNR_5</bpmn:outgoing>
    </bpmn:serviceTask>
    <bpmn:endEvent id="End_NR" name="Note de Renseignement délivrée en ligne (&lt; 24h)">
      <bpmn:incoming>FNR_5</bpmn:incoming>
    </bpmn:endEvent>
    <bpmn:sequenceFlow id="FNR_1" sourceRef="Start_NR" targetRef="Task_AuthPay"/>
    <bpmn:sequenceFlow id="FNR_2" sourceRef="Task_AuthPay" targetRef="Task_SpatialQuery"/>
    <bpmn:sequenceFlow id="FNR_3" sourceRef="Task_SpatialQuery" targetRef="Task_ValidSign"/>
    <bpmn:sequenceFlow id="FNR_4" sourceRef="Task_ValidSign" targetRef="Task_GenPDF"/>
    <bpmn:sequenceFlow id="FNR_5" sourceRef="Task_GenPDF" targetRef="End_NR"/>
  </bpmn:process>
  <bpmndi:BPMNDiagram id="BPMNDiagram_P02">
    <bpmndi:BPMNPlane id="BPMNPlane_P02" bpmnElement="Collab_NR_ToBe">
      <bpmndi:BPMNShape id="Shape_Part_NR" bpmnElement="Part_NR_ToBe" isHorizontal="true">
        <dc:Bounds x="120" y="60" width="980" height="420"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Lane_Citoyen" bpmnElement="Lane_Citoyen" isHorizontal="true">
        <dc:Bounds x="150" y="60" width="950" height="130"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Lane_SI" bpmnElement="Lane_SI" isHorizontal="true">
        <dc:Bounds x="150" y="190" width="950" height="150"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Lane_Topo" bpmnElement="Lane_Topo" isHorizontal="true">
        <dc:Bounds x="150" y="340" width="950" height="140"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Start_NR" bpmnElement="Start_NR">
        <dc:Bounds x="212" y="107" width="36" height="36"/>
        <bpmndi:BPMNLabel><dc:Bounds x="175" y="148" width="110" height="34"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_AuthPay" bpmnElement="Task_AuthPay">
        <dc:Bounds x="300" y="225" width="160" height="80"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_SpatialQuery" bpmnElement="Task_SpatialQuery">
        <dc:Bounds x="510" y="225" width="170" height="80"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_ValidSign" bpmnElement="Task_ValidSign">
        <dc:Bounds x="515" y="370" width="165" height="80"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_Task_GenPDF" bpmnElement="Task_GenPDF">
        <dc:Bounds x="740" y="225" width="170" height="80"/>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNShape id="Shape_End_NR" bpmnElement="End_NR">
        <dc:Bounds x="982" y="107" width="36" height="36"/>
        <bpmndi:BPMNLabel><dc:Bounds x="940" y="148" width="120" height="34"/></bpmndi:BPMNLabel>
      </bpmndi:BPMNShape>
      <bpmndi:BPMNEdge id="Edge_FNR_1" bpmnElement="FNR_1">
        <di:waypoint x="248" y="125"/>
        <di:waypoint x="274" y="125"/>
        <di:waypoint x="274" y="265"/>
        <di:waypoint x="300" y="265"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_FNR_2" bpmnElement="FNR_2">
        <di:waypoint x="460" y="265"/>
        <di:waypoint x="510" y="265"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_FNR_3" bpmnElement="FNR_3">
        <di:waypoint x="595" y="305"/>
        <di:waypoint x="595" y="370"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_FNR_4" bpmnElement="FNR_4">
        <di:waypoint x="680" y="410"/>
        <di:waypoint x="825" y="410"/>
        <di:waypoint x="825" y="305"/>
      </bpmndi:BPMNEdge>
      <bpmndi:BPMNEdge id="Edge_FNR_5" bpmnElement="FNR_5">
        <di:waypoint x="910" y="265"/>
        <di:waypoint x="945" y="265"/>
        <di:waypoint x="945" y="125"/>
        <di:waypoint x="982" y="125"/>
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
    print("Generated MEGA HOPEX kit:")
    print(" - CSVs:", os.listdir(CSV_DIR))
    print(" - ArchiMate XML:", archi)
    print(" - BPMN 2.0 XMLs:", b1, b2)
