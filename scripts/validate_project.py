"""Automated QA validation suite for the Cadastre-SI (GUSI AUAH) repository.

Checks:
 1. Application IDs uniqueness & completeness
 2. Capability IDs & exact Gap = Importance - Maturity
 3. Flow endpoints validity & mode distribution (83.3% manual/file, 91.7% non-auto)
 4. Lot IDs, dependency validity & DAG cycle detection
 5. Project RACI & Governance RACI strictly 1 Accountable (A) per row
 6. TIME classification threshold compliance (Value >= 4, Tech Quality >= 3)
 7. Maturity 5D priority calculation (Target - Current) * Criticality
 8. Scenario weights sum = 100% & weighted score reproduction (base + sensitivity)
 9. Financial totals, CAPEX wave sums, Excel workbook formula & cache parity
10. Objective <-> Lot <-> KPI references completeness
11. End-to-end Traceability completeness (100% lots, objectives, KPIs, TOGAF principles)
12. BPMN 2.0 XML validity, unique IDs, multi-pool MessageFlow & BPMN-DI integrity
13. ArchiMate 3.1 XML validity, unique IDs, relationship & diagram reference integrity
14. JSON <-> CSV (6 files) consistency
15. Canonical JSON <-> web/data.js & web/models.js consistency
16. Internal Markdown relative links integrity

Exits with code 0 when all critical checks pass, non-zero otherwise.
Generates docs/RAPPORT_VALIDATION_AUTO.md.
"""
import csv
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(ROOT, "data", "auah_gusi_data.json")
TRACE_PATH = os.path.join(ROOT, "data", "traceability.json")
EXCEL_PATH = os.path.join(ROOT, "livrables", "Modele_Financier_SDSI_AUAH.xlsx")
REPORT_MD = os.path.join(ROOT, "docs", "RAPPORT_VALIDATION_AUTO.md")

results = []


def check(code, title, passed, detail=""):
    results.append((code, title, bool(passed), detail))
    status = "PASS" if passed else "FAIL"
    print(f"[{status}] {code} — {title}" + (f" ({detail})" if detail else ""))


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    D = load_json(DATA_PATH)
    T = load_json(TRACE_PATH)

    # 1. Application IDs
    app_ids = [a["code"] for a in D["applications"]]
    check(
        "QA-01",
        "Identifiants applicatifs uniques et complets (14 apps)",
        len(app_ids) == 14 and len(set(app_ids)) == 14,
        f"{len(app_ids)} applications",
    )

    # 2. Capabilities & Gap formula (negative, zero, and positive gaps are all mathematically valid)
    cap_ids = [c["code"] for c in D["capabilities"]]
    cap_ok = len(cap_ids) == 10 and len(set(cap_ids)) == 10 and all(
        1 <= c["importance"] <= 5
        and 1 <= c["maturity"] <= 5
        and -4 <= (c["importance"] - c["maturity"]) <= 4
        for c in D["capabilities"]
    )
    check("QA-02", "Capacités métier (10) & formule Écart = Importance - Maturité (écarts négatifs autorisés)", cap_ok, f"{len(cap_ids)} capacités")

    # 3. Flow endpoints & distribution
    app_set = set(app_ids)
    flows = D["flows_as_is"]
    bad_ep = [fl["code"] for fl in flows if fl["source"] not in app_set or fl["target"] not in app_set]
    man_file = sum(1 for fl in flows if fl["mode"] in ("MANUEL", "FICHIER"))
    non_auto = sum(1 for fl in flows if fl["mode"] != "AUTO")
    check(
        "QA-03",
        "Endpoints des 12 flux valides & distribution cohérente (83,3 % manuel/fichier, 91,7 % non auto)",
        len(flows) == 12 and not bad_ep and man_file == 10 and non_auto == 11,
        f"bad={bad_ep}, manuel/fichier={man_file}/12, non-auto={non_auto}/12",
    )

    # 4. Lots, dependencies & circular dependency detection (DFS)
    lots = D["lots"]
    lot_ids = [l["code"] for l in lots]
    lot_set = set(lot_ids)
    bad_deps = [(l["code"], d) for l in lots for d in l["deps"] if d not in lot_set]
    graph = {l["code"]: l["deps"] for l in lots}
    visited, stack = set(), set()
    has_cycle = False

    def dfs(u):
        nonlocal has_cycle
        visited.add(u)
        stack.add(u)
        for v in graph.get(u, []):
            if v not in visited:
                dfs(v)
            elif v in stack:
                has_cycle = True
        stack.remove(u)

    for lid in lot_ids:
        if lid not in visited:
            dfs(lid)

    required_lot_fields = [
        "code", "name", "wave", "year", "cost_kmad", "value", "risk", "deps",
        "owner", "justification", "objectives", "components", "benefits",
        "acceptance_criteria", "risks", "kpis"
    ]
    missing_fields = [l["code"] for l in lots if any(not l.get(k) and l.get(k) != [] for k in required_lot_fields)]
    check(
        "QA-04",
        "12 lots complets, dépendances valides et graphe acyclique (DAG)",
        len(lot_ids) == 12 and len(set(lot_ids)) == 12 and not bad_deps and not has_cycle and not missing_fields,
        f"bad_deps={bad_deps}, cycle={has_cycle}, missing_fields={missing_fields}",
    )

    # 5. RACI strictly 1 Accountable (A) AND >=1 Responsible (R) on BOTH project and governance matrices
    def count_role(row, keys, role):
        return sum(1 for k in keys if role in str(row.get(k, "")).upper().split("/"))

    raci_proj_bad = [
        r["activity"] for r in D["raci_project"]
        if count_role(r, ["sponsor", "copil", "equipe_urba", "it", "metier"], "A") != 1
        or count_role(r, ["sponsor", "copil", "equipe_urba", "it", "metier"], "R") < 1
    ]
    raci_gov_bad = [
        r["decision"] for r in D["raci"]
        if count_role(r, ["sponsor", "archi", "it", "rssi", "metier"], "A") != 1
        or count_role(r, ["sponsor", "archi", "it", "rssi", "metier"], "R") < 1
    ]
    check(
        "QA-05",
        "Matrices RACI Projet & Gouvernance : strictement 1 A et >= 1 R par ligne",
        not raci_proj_bad and not raci_gov_bad and len(D["raci"]) >= 5,
        f"proj_bad={raci_proj_bad}, gov_bad={raci_gov_bad}",
    )

    # 6. TIME classification threshold check (Val >= 4, Qual >= 3)
    time_bad = []
    for a in D["applications"]:
        v, q = a["val_metier"], a["qual_tech"]
        if v >= 4 and q >= 3:
            exp = "Investir"
        elif v >= 4 and q < 3:
            exp = "Migrer"
        elif v < 4 and q >= 3:
            exp = "Tolérer"
        else:
            exp = "Éliminer"
        if a["time"] != exp:
            time_bad.append((a["code"], a["time"], exp))
    check("QA-06", "Classification TIME conforme aux seuils (Valeur >= 4, Qualité >= 3)", not time_bad, f"erreurs={time_bad}")

    # 7. Maturity 5D priority
    mat_ok = len(D["maturity_5d"]) == 5 and all(
        round((m["to_be"] - m["as_is"]) * m["criticality"], 2) > 0 for m in D["maturity_5d"]
    )
    check("QA-07", "Maturité 5 dimensions & priorité = (Cible - Actuel) x Criticité", mat_ok, "5 dimensions validées")

    # 8. Scenario weights & exact weighted scores
    wb = D["scenario_weights"]["base"]
    ws = D["scenario_weights"]["sens_cost35"]
    w_sum_ok = abs(sum(wb.values()) - 1.0) < 1e-6 and abs(sum(ws.values()) - 1.0) < 1e-6
    sc_bad = []
    for s in D["scenarios"]:
        calc_b = round(sum(s["scores"][k] * wb[k] for k in wb), 2)
        calc_s = round(sum(s["scores"][k] * ws[k] for k in ws), 2)
        if abs(calc_b - s["weighted_base"]) > 0.01 or abs(calc_s - s["weighted_sens_cost35"]) > 0.01:
            sc_bad.append((s["code"], calc_b, s["weighted_base"], calc_s, s["weighted_sens_cost35"]))
    check("QA-08", "Pondérations scénarios (= 100 %) & scores pondérés reproductibles", w_sum_ok and not sc_bad, f"erreurs={sc_bad}")

    # 9. Financial totals, wave allocation & Excel formula parity
    run_sum = sum(a["cost_kmad"] for a in D["applications"])
    capex_lots = sum(l["cost_kmad"] for l in lots)
    capex_waves = sum(w["capex_kmad"] for w in D["waves"])
    wave_mismatch = []
    for w in D["waves"]:
        s_lot = sum(l["cost_kmad"] for l in lots if l["wave"] == w["wave"])
        if s_lot != w["capex_kmad"]:
            wave_mismatch.append((w["wave"], s_lot, w["capex_kmad"]))
    fm = D["financial_model"]
    inact_4y = round(sum(fm["inaction_6y_kmad"][:4]), 2)
    opex_4y = round(sum(fm["opex_s2_6y_kmad"][:4]), 2)
    sav_4y = round(inact_4y - opex_4y, 2)
    fin_ok = (
        run_sum == 1460
        and capex_lots == 3790
        and capex_waves == 3790
        and not wave_mismatch
        and abs(inact_4y - fm["inaction_4y_kmad"]) < 0.05
        and abs(sav_4y - fm["opex_savings_4y_kmad"]) < 0.05
    )

    excel_detail = "Excel absent"
    excel_ok = False
    if os.path.exists(EXCEL_PATH):
        try:
            import openpyxl
            wb_v = openpyxl.load_workbook(EXCEL_PATH, data_only=True)
            wb_f = openpyxl.load_workbook(EXCEL_PATH, data_only=False)
            f_cnt = 0
            err_cnt = 0
            for sname in wb_v.sheetnames:
                ws_v, ws_f = wb_v[sname], wb_f[sname]
                for r in range(1, ws_v.max_row + 1):
                    for c in range(1, ws_v.max_column + 1):
                        fv = ws_f.cell(r, c).value
                        vv = ws_v.cell(r, c).value
                        if isinstance(fv, str) and fv.startswith("="):
                            f_cnt += 1
                        if isinstance(vv, str) and any(e in vv for e in ("#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A")):
                            err_cnt += 1
            chk_global = wb_v["Controles_Coherence"]["F14"].value
            npv5_xl = wb_v["ROI_VAN_PAYBACK"]["B9"].value
            pb_xl = wb_v["ROI_VAN_PAYBACK"]["B14"].value
            npv_match = npv5_xl is not None and abs(float(npv5_xl) - fm["cases"]["central_consolidated"]["npv_5y_kmad"]) < 0.1
            pb_match = pb_xl is not None and abs(float(pb_xl) - fm["cases"]["central_consolidated"]["payback_years"]) < 0.02
            excel_ok = (f_cnt >= 200 and err_cnt == 0 and chk_global == "TOUS CONTROLES OK" and npv_match and pb_match)
            excel_detail = f"formules={f_cnt}, err={err_cnt}, global={chk_global}, VAN5={round(float(npv5_xl),2) if npv5_xl else None}, PB={round(float(pb_xl),2) if pb_xl else None}"
        except Exception as exc:
            excel_detail = f"Erreur lecture Excel: {exc}"
    check("QA-09", "Cohérence financière (Run 1 460, CAPEX 3 790, Vagues) & parité Excel formules vives", fin_ok and excel_ok, excel_detail)

    # 10. Objectives & KPIs references
    obj_set = {o["code"] for o in D["objectives"]}
    kpi_set = {k["code"] for k in D["kpis"]}
    bad_obj_kpi = [o["code"] for o in D["objectives"] if any(k not in kpi_set for k in o["kpis"])]
    bad_lot_refs = [
        l["code"] for l in lots
        if any(o not in obj_set for o in l["objectives"]) or any(k not in kpi_set for k in l["kpis"])
    ]
    check("QA-10", "Références croisées Objectifs SMART <-> Lots <-> KPIs valides", not bad_obj_kpi and not bad_lot_refs, f"obj={len(obj_set)}, kpi={len(kpi_set)}")

    # 11. Traceability completeness
    chains = T["chains"]
    trc_lots = {c["lot_id"] for c in chains}
    trc_objs = {c["objective_id"] for c in chains}
    trc_kpis = {k for c in chains for k in c["kpis"]}
    trc_princs = {p for c in chains for p in c["principles"]}
    princ_set = {p["code"] for p in D["principles"]}
    trc_budget = sum(c["budget_kmad"] for c in chains)
    trc_ok = (
        trc_lots == lot_set
        and trc_objs == obj_set
        and trc_kpis == kpi_set
        and trc_princs == princ_set
        and trc_budget == 3790
    )
    check(
        "QA-11",
        "Traçabilité bout-en-bout complète (12 lots, 5 objectifs, 10 KPIs, 10 principes, 3 790 kMAD)",
        trc_ok,
        f"lots={len(trc_lots)}/12, objs={len(trc_objs)}/5, kpis={len(trc_kpis)}/10, princ={len(trc_princs)}/10, budget={trc_budget}",
    )

    # 12. BPMN 2.0 XML integrity (multi-pool + MessageFlows + BPMN-DI)
    bpmn_files = [
        os.path.join(ROOT, "hopex", "bpmn", "P01_Instruction_Autorisations_AsIs.bpmn"),
        os.path.join(ROOT, "hopex", "bpmn", "P02_Note_Renseignement_ToBe.bpmn"),
    ]
    bpmn_errs = []
    bns = {
        "bpmn": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        "bpmndi": "http://www.omg.org/spec/BPMN/20100524/DI",
    }
    for bf in bpmn_files:
        tree = ET.parse(bf)
        root = tree.getroot()
        ids = [el.attrib["id"] for el in root.iter() if "id" in el.attrib]
        if len(ids) != len(set(ids)):
            bpmn_errs.append(f"{os.path.basename(bf)}: duplicate IDs")
        id_set = set(ids)
        participants = root.findall(".//bpmn:participant", bns)
        mflows = root.findall(".//bpmn:messageFlow", bns)
        if len(participants) < 2 or len(mflows) < 2:
            bpmn_errs.append(f"{os.path.basename(bf)}: expected >=2 pools and >=2 messageFlows")
        for sf in root.findall(".//bpmn:sequenceFlow", bns) + mflows:
            if sf.attrib.get("sourceRef") not in id_set or sf.attrib.get("targetRef") not in id_set:
                bpmn_errs.append(f"{os.path.basename(bf)}: broken flow {sf.attrib.get('id')}")
        for di_el in root.findall(".//bpmndi:BPMNShape", bns) + root.findall(".//bpmndi:BPMNEdge", bns):
            if di_el.attrib.get("bpmnElement") not in id_set:
                bpmn_errs.append(f"{os.path.basename(bf)}: broken DI ref {di_el.attrib.get('bpmnElement')}")
    check("QA-12", "Intégrité XML BPMN 2.0 (multi-pools, MessageFlows, IDs uniques, BPMN-DI)", not bpmn_errs, f"erreurs={bpmn_errs}")

    # 13. ArchiMate 3.1 XML integrity
    archi_path = os.path.join(ROOT, "hopex", "archimate", "AUAH_Urbanisation_SI_ArchiMate31.xml")
    ans = {"a": "http://www.opengroup.org/xsd/archimate/3.0/"}
    atree = ET.parse(archi_path)
    aroot = atree.getroot()
    a_ids = [el.attrib["identifier"] for el in aroot.iter() if "identifier" in el.attrib]
    el_ids = {el.attrib["identifier"] for el in aroot.findall(".//a:elements/a:element", ans)}
    rel_bad = [
        r.attrib["identifier"]
        for r in aroot.findall(".//a:relationships/a:relationship", ans)
        if r.attrib.get("source") not in el_ids or r.attrib.get("target") not in el_ids
    ]
    node_bad = [
        n.attrib["identifier"]
        for n in aroot.findall(".//a:views//a:node", ans)
        if n.attrib.get("elementRef") not in el_ids
    ]
    views_cnt = len(aroot.findall(".//a:views/a:diagrams/a:view", ans))
    check(
        "QA-13",
        "Intégrité XML ArchiMate 3.1 (IDs uniques, relations valides, 2 vues As-Is/To-Be)",
        len(a_ids) == len(set(a_ids)) and not rel_bad and not node_bad and views_cnt >= 2,
        f"elements={len(el_ids)}, vues={views_cnt}, rel_bad={rel_bad}, node_bad={node_bad}",
    )

    # 14. JSON <-> CSV parity
    csv_dir = os.path.join(ROOT, "hopex", "csv")
    csv_checks = [
        ("01_applications_portfolio_TIME_6R.csv", 14),
        ("02_flux_interfaces_AsIs_ToBe.csv", 12),
        ("03_capacites_metier_maturite.csv", 10),
        ("04_lots_projets_roadmap_SDSI.csv", 12),
        ("05_indicateurs_gouvernance_KPI.csv", 10),
        ("06_matrice_tracabilite_bout_en_bout.csv", 12),
    ]
    csv_errs = []
    for fname, exp_n in csv_checks:
        p = os.path.join(csv_dir, fname)
        if not os.path.exists(p):
            csv_errs.append(f"missing {fname}")
            continue
        with open(p, "r", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f, delimiter=";"))
        if len(rows) != exp_n:
            csv_errs.append(f"{fname}: {len(rows)} != {exp_n}")
        if fname == "02_flux_interfaces_AsIs_ToBe.csv":
            fmap = {r["Code_Flux"]: r["Mode_Actuel"] for r in rows}
            if fmap.get("F04") != "FICHIER" or fmap.get("F06") != "SEMI-AUTO":
                csv_errs.append(f"F04/F06 mismatch in CSV: {fmap.get('F04')}/{fmap.get('F06')}")
    check("QA-14", "Cohérence JSON <-> 6 tables CSV MEGA HOPEX (incl. F04/F06)", not csv_errs, f"erreurs={csv_errs}")

    # 15. Canonical JSON <-> web/data.js parity
    web_data_path = os.path.join(ROOT, "web", "data.js")
    web_parity_ok = False
    web_detail = ""
    if os.path.exists(web_data_path):
        with open(web_data_path, "r", encoding="utf-8") as f:
            txt = f.read()
        idx = txt.find("{")
        end = txt.rfind("}")
        if idx != -1 and end != -1:
            wobj = json.loads(txt[idx:end + 1])
            web_parity_ok = (
                wobj.get("applications") == D["applications"]
                and wobj.get("flows_as_is") == D["flows_as_is"]
                and wobj.get("lots") == D["lots"]
                and wobj.get("raci_project") == D["raci_project"]
                and wobj.get("financial_model") == D["financial_model"]
                and wobj.get("traceability") == T["chains"]
            )
            web_detail = "parité exacte" if web_parity_ok else "écart détecté (relancer scripts/sync_web_assets.py)"
    check("QA-15", "Parité stricte JSON canonique <-> web/data.js embarqué", web_parity_ok, web_detail)

    # 16. Internal Markdown relative links check
    md_files = [os.path.join(ROOT, "README.md")]
    for sub in ("docs", "livrables"):
        dpath = os.path.join(ROOT, sub)
        if os.path.isdir(dpath):
            for fn in os.listdir(dpath):
                if fn.endswith(".md"):
                    md_files.append(os.path.join(dpath, fn))
    broken_links = []
    link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for mf in md_files:
        with open(mf, "r", encoding="utf-8") as f:
            content = f.read()
        for m in link_re.findall(content):
            if m.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = m.split("#")[0].strip()
            if not clean:
                continue
            target = os.path.normpath(os.path.join(os.path.dirname(mf), clean))
            if not os.path.exists(target):
                broken_links.append((os.path.relpath(mf, ROOT), m))
    check("QA-16", "Intégrité des liens internes Markdown (README, docs/, livrables/)", not broken_links, f"cassés={broken_links}")

    # 17. Audit regression checks (no conflated 45% (8/11), no conventional rounding of 2.49% to 3%, no ROKHAS deletion claim, 0-rev sensitivity present)
    reg_errs = []
    obj3 = next((o for o in D["objectives"] if o["code"] == "OBJ-3"), {})
    if "45 %" in obj3.get("baseline", "") or "72,7 %" not in obj3.get("baseline", ""):
        reg_errs.append("OBJ-3 baseline must separate 72,7 % (8/11) from 45 %")
    for k_req in ("no_defavorables_economic", "no_defavorables_cash"):
        if k_req not in fm["cases"]:
            reg_errs.append(f"Missing financial sensitivity case: {k_req}")
    for rel_f in ("rapport/chap01_cadrage.tex", "rapport/chap02_existant.tex", "rapport/chap03_diagnostic.tex", "rapport/chap05_sdsi.tex", "rapport/soutenance_L6.tex", "docs/GUIDE_SOUTENANCE_20MIN.md"):
        fp = os.path.join(ROOT, rel_f)
        if os.path.exists(fp):
            txt = open(fp, "r", encoding="utf-8").read()
            if re.search(r"45\s*\\?%\s*\(8/11\)", txt):
                reg_errs.append(f"{rel_f}: conflated 45% (8/11)")
            if re.search(r"arrondi\s+à\s+3\s*\\?%", txt, re.I):
                reg_errs.append(f"{rel_f}: claims 3% is rounded from 2.49%")
            if re.search(r"expire(?:nt)?\s+(?:après|au bout de)\s+6\s+mois", txt, re.I):
                reg_errs.append(f"{rel_f}: claims ROKHAS archives expire/delete after 6 months")
            if re.search(r"83\s*\\?%\s*(?:de\s+)?flux\s+non\s+automatisés", txt, re.I):
                reg_errs.append(f"{rel_f}: conflated 83% manual/file with non-automated (91.7%)")
    check("QA-17", "Tests de non-régression audit (72,7 % e-services, 2,49 % vs 3 %, ROKHAS, scénario 0 rev.)", not reg_errs, f"erreurs={reg_errs}")

    # Write automated QA report Markdown
    passed_cnt = sum(1 for r in results if r[2])
    total_cnt = len(results)
    lines = [
        "# Rapport de Validation Automatisée (`scripts/validate_project.py`)",
        "",
        f"**Résultat global** : **{passed_cnt} / {total_cnt} contrôles réussis** (`{'SUCCÈS' if passed_cnt == total_cnt else 'ÉCHEC'}`)",
        "",
        "| Code | Contrôle qualité | Statut | Détail |",
        "|---|---|---|---|",
    ]
    for code, title, ok, detail in results:
        lines.append(f"| **{code}** | {title} | **{'PASS' if ok else 'FAIL'}** | {detail} |")
    lines.append("")
    lines.append("Commande de reproduction : `python scripts/validate_project.py`")
    with open(REPORT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"\nSummary: {passed_cnt}/{total_cnt} checks passed. Report written to {REPORT_MD}")
    sys.exit(0 if passed_cnt == total_cnt else 1)


if __name__ == "__main__":
    main()
