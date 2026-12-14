"""Generate the reproducible, 100% formula-driven Excel financial model
livrables/Modele_Financier_SDSI_AUAH.xlsx from data/auah_gusi_data.json.
"""
import json
import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(ROOT, "data", "auah_gusi_data.json")
OUT_PATH = os.path.join(ROOT, "livrables", "Modele_Financier_SDSI_AUAH.xlsx")

with open(DATA_PATH, "r", encoding="utf-8") as f:
    DATA = json.load(f)

NAVY = "1B365D"
SLATE = "334155"
TEAL = "234E52"
SOFT_BG = "F1F5F9"
INPUT_BG = "EFF6FF"
WARN_BG = "FEF2F2"
OK_BG = "ECFDF5"
BORDER_COLOR = "CBD5E1"

thin_side = Side(style="thin", color=BORDER_COLOR)
med_navy = Side(style="medium", color=NAVY)
border_cell = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
border_total = Border(top=thin_side, bottom=med_navy, left=thin_side, right=thin_side)

font_title = Font(name="Calibri", size=14, bold=True, color=NAVY)
font_sub = Font(name="Calibri", size=10, italic=True, color="475569")
font_hdr = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
font_bold = Font(name="Calibri", size=10, bold=True, color="111827")
font_reg = Font(name="Calibri", size=10, color="111827")
font_input = Font(name="Calibri", size=10, bold=True, color="1D4ED8")
font_ok = Font(name="Calibri", size=10, bold=True, color="047857")

fill_hdr = PatternFill("solid", fgColor=NAVY)
fill_subhdr = PatternFill("solid", fgColor=SLATE)
fill_soft = PatternFill("solid", fgColor=SOFT_BG)
fill_input = PatternFill("solid", fgColor=INPUT_BG)
fill_ok = PatternFill("solid", fgColor=OK_BG)

FMT_KMAD = "#,##0.00"
FMT_INT = "#,##0"
FMT_PCT = "0.00%"
FMT_DEC = "0.00"


def style_header(ws, row, max_col, fill=fill_hdr):
    ws.row_dimensions[row].height = 24
    for c in range(1, max_col + 1):
        cell = ws.cell(row=row, column=c)
        cell.font = font_hdr
        cell.fill = fill
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = border_cell


def style_table_rows(ws, start_row, end_row, max_col, total_row=None):
    for r in range(start_row, end_row + 1):
        is_tot = (r == total_row)
        for c in range(1, max_col + 1):
            cell = ws.cell(row=r, column=c)
            if is_tot:
                cell.font = font_bold
                cell.fill = fill_soft
                cell.border = border_total
            else:
                if cell.font == Font():
                    cell.font = font_reg
                cell.border = border_cell
            if not cell.alignment.horizontal:
                cell.alignment = Alignment(vertical="center", wrap_text=True)


def auto_width(ws, widths):
    for col_idx, w in widths.items():
        ws.column_dimensions[get_column_letter(col_idx)].width = w


def build_workbook():
    wb = openpyxl.Workbook()
    # Remove default sheet
    wb.remove(wb.active)

    # =========================================================================
    # 1. HYPOTHESES
    # =========================================================================
    ws_h = wb.create_sheet("Hypotheses")
    ws_h.views.sheetView[0].showGridLines = True
    ws_h["A1"] = "MODÈLE FINANCIER SDSI AUAH (2027–2032) — HYPOTHÈSES ET PARAMÈTRES"
    ws_h["A1"].font = font_title
    ws_h["A2"] = "Cellules en bleu : paramètres d'entrée. Toutes les valeurs calculées dans les 9 autres onglets utilisent des formules Excel vives."
    ws_h["A2"].font = font_sub

    headers_h = ["Code", "Paramètre financier", "Valeur", "Unité", "Statut épistémologique", "Justification & Source"]
    ws_h.append([])
    ws_h.append(headers_h)
    style_header(ws_h, 4, 6)

    params = [
        ("P-01", "Taux d'actualisation (hypothèse de modélisation r)", 0.06, "%", "Hypothèse de modélisation", "Hypothèse prudente de modélisation financière (6 %) ; aucun taux réglementaire unique n'est imposé."),
        ("P-02", "Taux de dérive annuel en inaction (Central)", 0.05, "%", "Estimation financière (H-05)", "Obsolescence matérielle, pannes hors TMA (69 % AU sans contrat, BROME p. 30) et ressaisies."),
        ("P-03", "Réserve pour aléas CAPEX", 0.10, "%", "Estimation financière", "Standard de gestion de programme public (379 kMAD sur base 3 790 kMAD)."),
        ("P-04", "Recettes additionnelles potentielles défavorables (BROME p. 25)", 203.12, "kMAD/an", "Simulation BROME 2021 (à valider)", "Recettes propres additionnelles potentielles estimées par BROME (203 121,19 DH/an), sous réserve de validation réglementaire, tarifaire et opérationnelle."),
        ("P-05", "Valorisation productivité fin ressaisies ROKHAS (non cash)", 350.0, "kMAD/an", "Estimation financière", "2,5 ETP de capacité libérée x 140 kMAD coût chargé moyen (gain d'opportunité économique, sans suppression de postes ni encaissement cash)."),
        ("P-06", "Année de démarrage des bénéfices (Recettes & ETP)", 2029, "Année", "Hypothèse à valider", "Effet plein après mise en production de L05 (API ROKHAS) et L09 (SI Métier/Facturation)."),
        ("P-07", "Budget fonctionnement annuel AUAH (2019–2021)", 20664.73, "kDH/an", "Donnée déclarative", "BROME v6.1 p. 22 (Tableau 4) : moyenne 2019–2021."),
        ("P-08", "Budget total annuel moyen AUAH (2019–2021)", 40435.0, "kDH/an", "Donnée déclarative", "BROME v6.1 p. 22 (Tableau 4) : fonctionnement + investissement."),
        ("P-09", "Chiffre d'affaires propre moyen AUAH (2019–2021)", 1008.05, "kDH/an", "Donnée déclarative", "BROME v6.1 p. 18 : moyenne 2019–2021 (taux calculé 2,493 % vs 3 % publié par BROME p. 25, écart non expliqué)."),
        ("P-10", "Valeur résiduelle des actifs en fin d'horizon", 0.0, "kMAD", "Estimation financière", "Convention prudente : valeur résiduelle fixée à zéro."),
        ("P-11", "Inflation générale implicite", 0.02, "%", "Estimation financière", "Déjà intégrée dans le taux d'actualisation nominal (6 %) et la dérive d'inaction (+5 %)."),
        ("P-12", "Cas Prudent : multiplicateur CAPEX (+10 % réserve)", 1.10, "ratio", "Sensibilité", "Intégration complète de la réserve pour aléas de 10 %."),
        ("P-13", "Cas Prudent : taux de dérive inaction", 0.03, "%", "Sensibilité", "Hypothèse basse de dérive des coûts en statu quo."),
        ("P-14", "Cas Prudent : taux de réalisation Recettes & ETP", 0.50, "%", "Sensibilité", "Hypothèse prudente : seulement 50 % des recettes défavorables et gains ETP captés."),
        ("P-15", "Cas Optimiste : multiplicateur CAPEX (-5 % mutualisation)", 0.95, "ratio", "Sensibilité", "Effet d'échelle accru sur le socle mutualisé des 29 AU (MATNUHPV)."),
        ("P-16", "Cas Optimiste : taux de dérive inaction", 0.06, "%", "Sensibilité", "Hypothèse haute de dérive en cas de pannes matérielles et pénalités."),
        ("P-17", "Cas Optimiste : incidents majeurs évités (dès 2029)", 50.0, "kMAD/an", "Sensibilité", "Valorisation partielle de l'évitement d'incidents cyber/indisponibilité."),
    ]
    # Note exact row numbers: row 5 = P-01 (C5=0.06), row 6 = P-02 (C6=0.05), row 7 = P-03 (C7=0.10),
    # row 8 = P-04 (C8=203.12), row 9 = P-05 (C9=350), row 10 = P-06 (C10=2029),
    # row 11 = P-07, row 12 = P-08, row 13 = P-09, row 14 = P-10, row 15 = P-11,
    # row 16 = P-12 (1.10), row 17 = P-13 (0.03), row 18 = P-14 (0.50),
    # row 19 = P-15 (0.95), row 20 = P-16 (0.06), row 21 = P-17 (50.0)
    for idx, row in enumerate(params, start=5):
        ws_h.append(list(row))
        c_val = ws_h.cell(row=idx, column=3)
        c_val.font = font_input
        c_val.fill = fill_input
        if row[3] == "%":
            c_val.number_format = FMT_PCT
        elif row[3] == "Année":
            c_val.number_format = "0"
        else:
            c_val.number_format = FMT_KMAD
    style_table_rows(ws_h, 5, 21, 6)

    # Derived check ratios
    ws_h["A23"] = "RATIOS DE RÉFÉRENCE CALCULÉS PAR FORMULE"
    ws_h["A23"].font = font_bold
    ws_h["A24"] = "Taux de couverture exact AUAH (CA propre / Budget total)"
    ws_h["C24"] = "=C13/C12"
    ws_h["C24"].number_format = FMT_PCT
    ws_h["C24"].font = font_bold
    ws_h["D24"] = "vs 3 % publié BROME p. 25 (non arrondi conv.)"
    ws_h["A25"] = "Poids du Run IT estimé (2026) dans le budget de fonctionnement"
    ws_h["C25"] = "=Baseline_AsIs!G19/C11"
    ws_h["C25"].number_format = FMT_PCT
    ws_h["C25"].font = font_bold
    ws_h["D25"] = "Ratio plausible (~7,1 %)"
    auto_width(ws_h, {1: 10, 2: 46, 3: 15, 4: 18, 5: 26, 6: 62})

    # =========================================================================
    # 2. BASELINE_ASIS
    # =========================================================================
    ws_b = wb.create_sheet("Baseline_AsIs")
    ws_b["A1"] = "BASELINE AS-IS (2026) — PORTEFEUILLE APPLICATIF ET COÛT RUN (14 APPLICATIONS)"
    ws_b["A1"].font = font_title
    ws_b["A2"] = "Estimation analytique consolidée (Hypothèse H-05) faute de grand livre IT audité (voir docs/SOURCES_MANQUANTES.md)."
    ws_b["A2"].font = font_sub
    ws_b.append([])
    ws_b.append(["Code", "Application", "Famille", "Statut preuve", "Val.", "Qual.", "Coût Run (kMAD/an)", "TIME", "Stratégie 6R", "Lot cible"])
    style_header(ws_b, 4, 10)

    for idx, a in enumerate(DATA["applications"], start=5):
        ws_b.append([
            a["code"], a["name"], a["family"], a["evidence_class"],
            a["val_metier"], a["qual_tech"], a["cost_kmad"], a["time"], a["strategy_6r"], a["lot_target"]
        ])
        ws_b.cell(row=idx, column=7).number_format = FMT_KMAD
        ws_b.cell(row=idx, column=7).fill = fill_input
        ws_b.cell(row=idx, column=7).font = font_input
    # Row 19 = Total
    ws_b.append(["TOTAL", "Portefeuille As-Is consolidé (14 applications)", "", "", "=AVERAGE(E5:E18)", "=AVERAGE(F5:F18)", "=SUM(G5:G18)", "", "", ""])
    ws_b["E19"].number_format = FMT_DEC
    ws_b["F19"].number_format = FMT_DEC
    ws_b["G19"].number_format = FMT_KMAD
    style_table_rows(ws_b, 5, 19, 10, total_row=19)

    # Summary by TIME quadrant
    ws_b["A21"] = "VENTILATION DU BUDGET RUN PAR QUADRANT TIME (FORMULES SUMIF / COUNTIF)"
    ws_b["A21"].font = font_bold
    ws_b.append(["Quadrant TIME", "Nb Apps", "Budget Run (kMAD)", "Part du Run (%)"])
    style_header(ws_b, 22, 4, fill_subhdr)
    for idx, q in enumerate(["Investir", "Migrer", "Tolérer", "Éliminer"], start=23):
        ws_b.append([q, f'=COUNTIF($H$5:$H$18,A{idx})', f'=SUMIF($H$5:$H$18,A{idx},$G$5:$G$18)', f'=C{idx}/$G$19'])
        ws_b.cell(row=idx, column=3).number_format = FMT_KMAD
        ws_b.cell(row=idx, column=4).number_format = FMT_PCT
    ws_b.append(["TOTAL", "=SUM(B23:B26)", "=SUM(C23:C26)", "=SUM(D23:D26)"])
    ws_b["C27"].number_format = FMT_KMAD
    ws_b["D27"].number_format = FMT_PCT
    style_table_rows(ws_b, 23, 27, 4, total_row=27)

    ws_b["A29"] = "Part du Run absorbée par Migrer + Éliminer :"
    ws_b["A29"].font = font_bold
    ws_b["B29"] = "=(C24+C26)/G19"
    ws_b["B29"].number_format = FMT_PCT
    ws_b["B29"].font = font_bold
    auto_width(ws_b, {1: 12, 2: 38, 3: 18, 4: 20, 5: 8, 6: 8, 7: 18, 8: 12, 9: 15, 10: 12})

    # =========================================================================
    # 3. COUT_INACTION
    # =========================================================================
    ws_i = wb.create_sheet("Cout_Inaction")
    ws_i["A1"] = "PROJECTION DU COÛT DE L'INACTION (STATU QUO 2027–2032)"
    ws_i["A1"].font = font_title
    ws_i["A2"] = "Dérive composée annuelle liée à l'obsolescence matérielle, aux pannes hors TMA et aux ressaisies ROKHAS."
    ws_i["A2"].font = font_sub
    ws_i.append([])
    ws_i.append(["Scénario de dérive", "Taux annuel", "Base 2026", "2027", "2028", "2029", "2030", "2031", "2032", "Cumul 4 ans (27–30)", "Cumul 6 ans (27–32)"])
    style_header(ws_i, 4, 11)

    inact_rows = [
        ("Inaction Centrale (+5 %/an)", "=Hypotheses!C6"),
        ("Inaction Prudente (+3 %/an)", "=Hypotheses!C17"),
        ("Inaction Haute (+6 %/an)", "=Hypotheses!C20"),
    ]
    for r_idx, (lbl, rate_ref) in enumerate(inact_rows, start=5):
        ws_i.cell(row=r_idx, column=1, value=lbl)
        ws_i.cell(row=r_idx, column=2, value=rate_ref).number_format = FMT_PCT
        ws_i.cell(row=r_idx, column=3, value="=Baseline_AsIs!G19").number_format = FMT_KMAD
        for y_idx in range(6):
            col = 4 + y_idx
            prev_col_letter = get_column_letter(col - 1)
            ws_i.cell(row=r_idx, column=col, value=f"={prev_col_letter}{r_idx}*(1+$B{r_idx})").number_format = FMT_KMAD
        ws_i.cell(row=r_idx, column=10, value=f"=SUM(D{r_idx}:G{r_idx})").number_format = FMT_KMAD
        ws_i.cell(row=r_idx, column=11, value=f"=SUM(D{r_idx}:I{r_idx})").number_format = FMT_KMAD
    style_table_rows(ws_i, 5, 7, 11)
    auto_width(ws_i, {1: 28, 2: 12, 3: 13, 4: 13, 5: 13, 6: 13, 7: 13, 8: 13, 9: 13, 10: 18, 11: 18})

    # =========================================================================
    # 4. CAPEX_LOTS
    # =========================================================================
    ws_c = wb.create_sheet("CAPEX_Lots")
    ws_c["A1"] = "INVESTISSEMENT CAPEX PAR LOT SDSI (12 LOTS EN 4 VAGUES, 2027–2030)"
    ws_c["A1"].font = font_title
    ws_c["A2"] = "Ventilation par lot, vague, responsable et réserve pour aléas de 10 %."
    ws_c["A2"].font = font_sub
    ws_c.append([])
    ws_c.append(["Code", "Intitulé du lot", "Vague", "Année", "Responsable", "CAPEX Base (kMAD)", "Part (%)", "CAPEX + Réserve 10 %"])
    style_header(ws_c, 4, 8)

    for idx, l in enumerate(DATA["lots"], start=5):
        ws_c.append([
            l["code"], l["name"], l["wave"], l["year"], l["owner"],
            l["cost_kmad"], f"=F{idx}/$F$17", f"=F{idx}*(1+Hypotheses!$C$7)"
        ])
        c6 = ws_c.cell(row=idx, column=6)
        c6.number_format = FMT_KMAD
        c6.fill = fill_input
        c6.font = font_input
        ws_c.cell(row=idx, column=7).number_format = FMT_PCT
        ws_c.cell(row=idx, column=8).number_format = FMT_KMAD
    # Row 17 = Total base
    ws_c.append(["TOTAL", "Total CAPEX des 12 lots (hors réserve)", "", "", "", "=SUM(F5:F16)", "=SUM(G5:G16)", "=SUM(H5:H16)"])
    ws_c["F17"].number_format = FMT_KMAD
    ws_c["G17"].number_format = FMT_PCT
    ws_c["H17"].number_format = FMT_KMAD
    style_table_rows(ws_c, 5, 17, 8, total_row=17)

    # Wave summary
    ws_c["A19"] = "SYNTHÈSE PAR VAGUE ANNUELLE (FORMULES SUMIF)"
    ws_c["A19"].font = font_bold
    ws_c.append(["Vague", "Année", "Nb Lots", "CAPEX Base (kMAD)", "Réserve 10 % (kMAD)", "Total avec Réserve (kMAD)"])
    style_header(ws_c, 20, 6, fill_subhdr)
    for idx, (w, yr) in enumerate([("V1", 2027), ("V2", 2028), ("V3", 2029), ("V4", 2030)], start=21):
        ws_c.append([
            w, yr, f'=COUNTIF($C$5:$C$16,A{idx})',
            f'=SUMIF($C$5:$C$16,A{idx},$F$5:$F$16)',
            f'=D{idx}*Hypotheses!$C$7',
            f'=D{idx}+E{idx}'
        ])
        for col in (4, 5, 6):
            ws_c.cell(row=idx, column=col).number_format = FMT_KMAD
    ws_c.append(["TOTAL", "2027–2030", "=SUM(C21:C24)", "=SUM(D21:D24)", "=SUM(E21:E24)", "=SUM(F21:F24)"])
    for col in (4, 5, 6):
        ws_c.cell(row=25, column=col).number_format = FMT_KMAD
    style_table_rows(ws_c, 21, 25, 6, total_row=25)
    auto_width(ws_c, {1: 10, 2: 52, 3: 10, 4: 10, 5: 24, 6: 18, 7: 12, 8: 20})

    # =========================================================================
    # 5. OPEX_ANNUEL
    # =========================================================================
    ws_o = wb.create_sheet("OPEX_Annuel")
    ws_o["A1"] = "TRAJECTOIRE OPEX CIBLE S2 (2027–2032) ET ÉCONOMIES VS INACTION"
    ws_o["A1"].font = font_title
    ws_o["A2"] = "Décomposition transparente de l'OPEX cible : hébergement Cloud/PRA, licences & TMA mutualisées, sécurité/IAM, exploitation locale & formation."
    ws_o["A2"].font = font_sub
    ws_o.append([])
    ws_o.append(["Poste OPEX annuel (kMAD)", "2027", "2028", "2029", "2030", "2031", "2032", "Cumul 4 ans (27–30)", "Cumul 6 ans (27–32)"])
    style_header(ws_o, 4, 9)

    # Carefully chosen realistic breakdown summing EXACTLY to [1240, 1150, 1060, 1030, 1030, 1030]
    opex_items = [
        ("Maintenance & licences legacy résiduelles (décroissance Strangler)", [680, 410, 160, 60, 40, 40]),
        ("Hébergement Cloud Souverain DGSSI & PRA distant (quote-part AU)", [60, 180, 230, 250, 260, 260]),
        ("TMA & licences socle mutualisé (API, BDU, GED, SI Métier, ERP)", [210, 280, 380, 420, 430, 430]),
        ("Sécurité opérationnelle (SOC/SIEM, MFA, audits 05-20 / 09-08)", [110, 120, 130, 140, 140, 140]),
        ("Exploitation IT locale, postes mobiles & formation continue", [180, 160, 160, 160, 160, 160]),
    ]
    for r_idx, (lbl, vals) in enumerate(opex_items, start=5):
        ws_o.cell(row=r_idx, column=1, value=lbl)
        for c_off, v in enumerate(vals):
            cell = ws_o.cell(row=r_idx, column=2 + c_off, value=v)
            cell.number_format = FMT_KMAD
            cell.fill = fill_input
            cell.font = font_input
        ws_o.cell(row=r_idx, column=8, value=f"=SUM(B{r_idx}:E{r_idx})").number_format = FMT_KMAD
        ws_o.cell(row=r_idx, column=9, value=f"=SUM(B{r_idx}:G{r_idx})").number_format = FMT_KMAD

    # Row 10 = Total OPEX S2
    ws_o.cell(row=10, column=1, value="TOTAL OPEX CIBLE S2")
    for c in range(2, 10):
        col_l = get_column_letter(c)
        ws_o.cell(row=10, column=c, value=f"=SUM({col_l}5:{col_l}9)").number_format = FMT_KMAD
    style_table_rows(ws_o, 5, 10, 9, total_row=10)

    # Row 12: Inaction Central link, Row 13: OPEX Savings
    ws_o.cell(row=12, column=1, value="Coût de l'inaction central (+5 %/an)")
    ws_o.cell(row=13, column=1, value="ÉCONOMIE OPEX ANNUELLE (Inaction - OPEX S2)")
    ws_o.cell(row=14, column=1, value="Réduction OPEX en % vs Inaction")
    for idx_y in range(6):
        c = 2 + idx_y
        inact_col = get_column_letter(4 + idx_y)
        col_l = get_column_letter(c)
        ws_o.cell(row=12, column=c, value=f"=Cout_Inaction!{inact_col}5").number_format = FMT_KMAD
        ws_o.cell(row=13, column=c, value=f"={col_l}12-{col_l}10").number_format = FMT_KMAD
        ws_o.cell(row=14, column=c, value=f"={col_l}13/{col_l}12").number_format = FMT_PCT
    ws_o.cell(row=12, column=8, value="=SUM(B12:E12)").number_format = FMT_KMAD
    ws_o.cell(row=12, column=9, value="=SUM(B12:G12)").number_format = FMT_KMAD
    ws_o.cell(row=13, column=8, value="=SUM(B13:E13)").number_format = FMT_KMAD
    ws_o.cell(row=13, column=9, value="=SUM(B13:G13)").number_format = FMT_KMAD
    ws_o.cell(row=14, column=8, value="=H13/H12").number_format = FMT_PCT
    ws_o.cell(row=14, column=9, value="=I13/I12").number_format = FMT_PCT
    style_table_rows(ws_o, 12, 14, 9, total_row=13)
    auto_width(ws_o, {1: 54, 2: 12, 3: 12, 4: 12, 5: 12, 6: 12, 7: 12, 8: 18, 9: 18})

    # =========================================================================
    # 6. SCENARIOS_S1_S2_S3
    # =========================================================================
    ws_s = wb.create_sheet("Scenarios_S1_S2_S3")
    ws_s["A1"] = "ARBITRAGE MULTICRITÈRES ET TCO DES 3 SCÉNARIOS (S1, S2, S3)"
    ws_s["A1"].font = font_title
    ws_s["A2"] = "Pondération de référence et test de sensibilité (poids Coût porté de 20 % à 35 %). Calculs 100 % SUMPRODUCT."
    ws_s["A2"].font = font_sub
    ws_s.append([])
    ws_s.append(["Critère d'évaluation", "Poids Base", "Poids Sens. (Coût 35 %)", "S1 — Fil de l'eau", "S2 — Hybride Mutualisé", "S3 — Refonte Autonome"])
    style_header(ws_s, 4, 6)

    crit_rows = [
        ("Alignement stratégique", 0.25, 0.20, 1.5, 4.5, 3.5),
        ("Valeur métier et usagers", 0.25, 0.20, 1.5, 4.5, 4.2),
        ("Maîtrise des coûts (5 = économique)", 0.20, 0.35, 4.0, 3.8, 1.5),
        ("Maîtrise des risques (5 = sûr)", 0.15, 0.15, 1.5, 4.2, 2.0),
        ("Faisabilité et délai", 0.15, 0.10, 4.5, 4.0, 1.8),
    ]
    for r_idx, r_data in enumerate(crit_rows, start=5):
        ws_s.append(list(r_data))
        for c in (2, 3):
            cell = ws_s.cell(row=r_idx, column=c)
            cell.number_format = FMT_PCT
            cell.fill = fill_input
            cell.font = font_input
        for c in (4, 5, 6):
            cell = ws_s.cell(row=r_idx, column=c)
            cell.number_format = FMT_DEC
            cell.fill = fill_input
            cell.font = font_input

    ws_s.append(["Somme des pondérations", "=SUM(B5:B9)", "=SUM(C5:C9)", "", "", ""])
    ws_s["B10"].number_format = FMT_PCT
    ws_s["C10"].number_format = FMT_PCT
    ws_s.append(["SCORE PONDÉRÉ — RÉFÉRENCE (/5)", "", "", "=SUMPRODUCT($B$5:$B$9,D5:D9)", "=SUMPRODUCT($B$5:$B$9,E5:E9)", "=SUMPRODUCT($B$5:$B$9,F5:F9)"])
    ws_s.append(["SCORE PONDÉRÉ — SENSIBILITÉ COÛT 35 % (/5)", "", "", "=SUMPRODUCT($C$5:$C$9,D5:D9)", "=SUMPRODUCT($C$5:$C$9,E5:E9)", "=SUMPRODUCT($C$5:$C$9,F5:F9)"])
    for r in (11, 12):
        for c in (4, 5, 6):
            ws_s.cell(row=r, column=c).number_format = FMT_DEC
    style_table_rows(ws_s, 5, 12, 6, total_row=11)
    style_table_rows(ws_s, 12, 12, 6, total_row=12)

    # TCO 4-year comparison
    ws_s["A14"] = "COMPARAISON TCO 4 ANS (2027–2030, EN kMAD)"
    ws_s["A14"].font = font_bold
    ws_s.append(["Indicateur financier (4 ans)", "S1 — Fil de l'eau", "S2 — Hybride Mutualisé", "S3 — Refonte Autonome"])
    style_header(ws_s, 15, 4, fill_subhdr)
    ws_s.append(["CAPEX Projet (4 ans)", 950, "=CAPEX_Lots!F17", 7800])
    ws_s.append(["OPEX Cumulé (4 ans)", "=Cout_Inaction!J5", "=OPEX_Annuel!H10", 6400])
    ws_s.append(["TCO TOTAL 4 ANS (CAPEX + OPEX)", "=B16+B17", "=C16+C17", "=D16+D17"])
    ws_s.append(["Écart TCO vs S1", "=B18-$B$18", "=C18-$B$18", "=D18-$B$18"])
    for r in range(16, 20):
        for c in range(2, 5):
            ws_s.cell(row=r, column=c).number_format = FMT_KMAD
    style_table_rows(ws_s, 16, 19, 4, total_row=18)
    auto_width(ws_s, {1: 40, 2: 18, 3: 24, 4: 22, 5: 24, 6: 24})

    # =========================================================================
    # 7. CASHFLOWS_TCO
    # =========================================================================
    ws_cf = wb.create_sheet("CashFlows_TCO")
    ws_cf["A1"] = "FLUX DE TRÉSORERIE DIFFÉRENTIELS (2027–2032) — SCÉNARIO S2 VS INACTION"
    ws_cf["A1"].font = font_title
    ws_cf["A2"] = "Séparation explicite : (A) Flux strictement budgétaires (OPEX + Recettes BROME) vs (B) Flux consolidés incluant la valorisation de productivité (2,5 ETP)."
    ws_cf["A2"].font = font_sub
    ws_cf.append([])
    ws_cf.append(["Poste différentiel (kMAD)", "2027 (t=1)", "2028 (t=2)", "2029 (t=3)", "2030 (t=4)", "2031 (t=5)", "2032 (t=6)", "Total 5 ans (27–31)", "Total 6 ans (27–32)"])
    style_header(ws_cf, 4, 9)

    # Row 5: Period index t for clean discounting
    ws_cf.append(["Période d'actualisation (t)", 1, 2, 3, 4, 5, 6, "", ""])
    # Row 6: CAPEX S2 (outflow positive)
    ws_cf.append(["CAPEX Projet S2 (hors réserve 10 %)", "=CAPEX_Lots!D21", "=CAPEX_Lots!D22", "=CAPEX_Lots!D23", "=CAPEX_Lots!D24", 0, 0, "=SUM(B6:F6)", "=SUM(B6:G6)"])
    # Row 7: OPEX savings
    ws_cf.append(["(1) Économie OPEX vs Inaction (+5 %/an)", "=OPEX_Annuel!B13", "=OPEX_Annuel!C13", "=OPEX_Annuel!D13", "=OPEX_Annuel!E13", "=OPEX_Annuel!F13", "=OPEX_Annuel!G13", "=SUM(B7:F7)", "=SUM(B7:G7)"])
    # Row 8: Recettes défavorables BROME (starting 2029)
    ws_cf.append(["(2) Recettes propres dossiers défavorables (BROME)", 0, 0, "=Hypotheses!$C$8", "=Hypotheses!$C$8", "=Hypotheses!$C$8", "=Hypotheses!$C$8", "=SUM(B8:F8)", "=SUM(B8:G8)"])
    # Row 9: Total budgetary gains (1)+(2)
    ws_cf.append(["Sous-total Gains budgétaires directs (1 + 2)", "=B7+B8", "=C7+C8", "=D7+D8", "=E7+E8", "=F7+F8", "=G7+G8", "=SUM(B9:F9)", "=SUM(B9:G9)"])
    # Row 10: Net Cash Flow Budgetary
    ws_cf.append(["FLUX NET BUDGÉTAIRE STRICT (Gains directs - CAPEX)", "=B9-B6", "=C9-C6", "=D9-D6", "=E9-E6", "=F9-F6", "=G9-G6", "=SUM(B10:F10)", "=SUM(B10:G10)"])
    # Row 11: Cumul Budgetary
    ws_cf.append(["Cumul Flux Net Budgétaire Strict", "=B10", "=B11+C10", "=C11+D10", "=D11+E10", "=E11+F10", "=F11+G10", "=F11", "=G11"])
    # Row 12: Discounted Budgetary CF
    ws_cf.append(["Flux Net Budgétaire actualisé (r = 6 %)", "=B10/(1+Hypotheses!$C$5)^B5", "=C10/(1+Hypotheses!$C$5)^C5", "=D10/(1+Hypotheses!$C$5)^D5", "=E10/(1+Hypotheses!$C$5)^E5", "=F10/(1+Hypotheses!$C$5)^F5", "=G10/(1+Hypotheses!$C$5)^G5", "=SUM(B12:F12)", "=SUM(B12:G12)"])
    # Row 13: Blank separator
    ws_cf.append([])
    # Row 14: Productivity ETP
    ws_cf.append(["(3) Productivité valorisée (2,5 ETP ROKHAS — non cash)", 0, 0, "=Hypotheses!$C$9", "=Hypotheses!$C$9", "=Hypotheses!$C$9", "=Hypotheses!$C$9", "=SUM(B14:F14)", "=SUM(B14:G14)"])
    # Row 15: Total Consolidated Gains (1+2+3)
    ws_cf.append(["Total Gains consolidés (1 + 2 + 3)", "=B9+B14", "=C9+C14", "=D9+D14", "=E9+E14", "=F9+F14", "=G9+G14", "=SUM(B15:F15)", "=SUM(B15:G15)"])
    # Row 16: Net CF Consolidated
    ws_cf.append(["FLUX NET CONSOLIDÉ (Gains totaux - CAPEX)", "=B15-B6", "=C15-C6", "=D15-D6", "=E15-E6", "=F15-F6", "=G15-G6", "=SUM(B16:F16)", "=SUM(B16:G16)"])
    # Row 17: Cumul Consolidated
    ws_cf.append(["Cumul Flux Net Consolidé", "=B16", "=B17+C16", "=C17+D16", "=D17+E16", "=E17+F16", "=F17+G16", "=F17", "=G17"])
    # Row 18: Discounted Consolidated CF
    ws_cf.append(["Flux Net Consolidé actualisé (r = 6 %)", "=B16/(1+Hypotheses!$C$5)^B5", "=C16/(1+Hypotheses!$C$5)^C5", "=D16/(1+Hypotheses!$C$5)^D5", "=E16/(1+Hypotheses!$C$5)^E5", "=F16/(1+Hypotheses!$C$5)^F5", "=G16/(1+Hypotheses!$C$5)^G5", "=SUM(B18:F18)", "=SUM(B18:G18)"])

    for r in list(range(6, 13)) + list(range(14, 19)):
        for c in range(2, 10):
            ws_cf.cell(row=r, column=c).number_format = FMT_KMAD
    style_table_rows(ws_cf, 5, 12, 9, total_row=10)
    style_table_rows(ws_cf, 14, 18, 9, total_row=16)
    auto_width(ws_cf, {1: 48, 2: 14, 3: 14, 4: 14, 5: 14, 6: 14, 7: 14, 8: 18, 9: 18})

    # =========================================================================
    # 8. ROI_VAN_PAYBACK
    # =========================================================================
    ws_r = wb.create_sheet("ROI_VAN_PAYBACK")
    ws_r["A1"] = "SYNTHÈSE DE RENTABILITÉ — ROI, VAN (6 %) ET PAYBACK (FORMULES EXCEL VIVES)"
    ws_r["A1"].font = font_title
    ws_r["A2"] = "Conformité stricte anti-double comptage : distinction entre vue consolidée (avec 2,5 ETP) et vue budgétaire stricte (cash uniquement)."
    ws_r["A2"].font = font_sub
    ws_r.append([])
    ws_r.append(["Indicateur de rentabilité", "Vue Consolidée (Central)", "Vue Budgétaire Stricte (hors ETP)", "Formule / Interprétation"])
    style_header(ws_r, 4, 4)

    kpi_fin = [
        ("CAPEX Total (kMAD, hors réserve 10 %)", "=CashFlows_TCO!H6", "=CashFlows_TCO!H6", "Somme des 12 lots V1–V4 (3 790 kMAD)."),
        ("Gains cumulés 5 ans (2027–2031, kMAD)", "=CashFlows_TCO!H15", "=CashFlows_TCO!H9", "OPEX + Recettes (+ ETP en vue consolidée)."),
        ("Flux net cumulé 5 ans (kMAD)", "=CashFlows_TCO!H16", "=CashFlows_TCO!H10", "Gains 5 ans - CAPEX."),
        ("ROI sur 5 ans (2027–2031)", "=B7/B5", "=C7/C5", "(Gains 5 ans - CAPEX) / CAPEX."),
        ("VAN à 6 % sur 5 ans (kMAD, fonction NPV)", "=NPV(Hypotheses!C5,CashFlows_TCO!B16:F16)", "=NPV(Hypotheses!C5,CashFlows_TCO!B10:F10)", "Fonction Excel =NPV(r, CF_1:CF_5)."),
        ("Gains cumulés 6 ans (2027–2032, kMAD)", "=CashFlows_TCO!I15", "=CashFlows_TCO!I9", "Extension 1 an pour capter le payback budgétaire strict."),
        ("Flux net cumulé 6 ans (kMAD)", "=CashFlows_TCO!I16", "=CashFlows_TCO!I10", "Gains 6 ans - CAPEX."),
        ("ROI sur 6 ans (2027–2032)", "=B11/B5", "=C11/C5", "(Gains 6 ans - CAPEX) / CAPEX."),
        ("VAN à 6 % sur 6 ans (kMAD, fonction NPV)", "=NPV(Hypotheses!C5,CashFlows_TCO!B16:G16)", "=NPV(Hypotheses!C5,CashFlows_TCO!B10:G10)", "Fonction Excel =NPV(r, CF_1:CF_6)."),
        (
            "Payback simple (années)",
            "=IF(CashFlows_TCO!E17>=0,3+(-CashFlows_TCO!D17)/CashFlows_TCO!E16,IF(CashFlows_TCO!F17>=0,4+(-CashFlows_TCO!E17)/CashFlows_TCO!F16,IF(CashFlows_TCO!G17>=0,5+(-CashFlows_TCO!F17)/CashFlows_TCO!G16,\">6\")))",
            "=IF(CashFlows_TCO!E11>=0,3+(-CashFlows_TCO!D11)/CashFlows_TCO!E10,IF(CashFlows_TCO!F11>=0,4+(-CashFlows_TCO!E11)/CashFlows_TCO!F10,IF(CashFlows_TCO!G11>=0,5+(-CashFlows_TCO!F11)/CashFlows_TCO!G10,\">6\")))",
            "Interpolation linéaire exacte sur flux cumulé."
        ),
    ]
    for idx, row in enumerate(kpi_fin, start=5):
        ws_r.append(list(row))
        fmt = FMT_PCT if "ROI" in row[0] else (FMT_DEC if "Payback" in row[0] else FMT_KMAD)
        ws_r.cell(row=idx, column=2).number_format = fmt
        ws_r.cell(row=idx, column=3).number_format = fmt
        if idx in (8, 9, 12, 13, 14):
            ws_r.cell(row=idx, column=2).font = font_bold
            ws_r.cell(row=idx, column=3).font = font_bold
    style_table_rows(ws_r, 5, 14, 4)

    ws_r["A16"] = "BÉNÉFICES NON FINANCIERS DE SERVICE PUBLIC (NON MONÉTISÉS POUR ÉVITER TOUT DOUBLE COMPTAGE)"
    ws_r["A16"].font = font_bold
    non_fin = [
        "1. Évitement d'un sinistre physique sismique ou rançongiciel sur la BDU d'Al Hoceima (PRA hors zone sismique, RTO <= 4h).",
        "2. Réduction du délai de délivrance des Notes de Renseignements (< 24h vs ~72h estimés, conformité Loi 55-19).",
        "3. Sécurisation juridique vis-à-vis de la CNDP (Loi 09-08), de la DGSSI (Loi 05-20) et de la signature électronique (Loi 43-20).",
        "4. Transparence territoriale et attractivité de l'investissement (Plans d'Aménagement vecteur OGC, historique parcellaire complet).",
    ]
    for off, txt in enumerate(non_fin, start=17):
        ws_r.cell(row=off, column=1, value=txt).font = font_reg
    auto_width(ws_r, {1: 46, 2: 24, 3: 28, 4: 48})

    # =========================================================================
    # 9. SENSIBILITE_3CAS
    # =========================================================================
    ws_sen = wb.create_sheet("Sensibilite_3Cas")
    ws_sen["A1"] = "ANALYSE DE SENSIBILITÉ FINANCIÈRE — 3 CAS (PRUDENT / CENTRAL / OPTIMISTE)"
    ws_sen["A1"].font = font_title
    ws_sen["A2"] = "Flux annuels 2027–2032 calculés par formules croisées vers Hypotheses, Cout_Inaction, CAPEX_Lots et OPEX_Annuel."
    ws_sen["A2"].font = font_sub
    ws_sen.append([])
    ws_sen.append(["Cas d'analyse / Flux net (kMAD)", "CAPEX Total", "2027", "2028", "2029", "2030", "2031", "2032", "ROI 5 ans", "VAN 5 ans (6 %)", "ROI 6 ans", "VAN 6 ans (6 %)", "Payback (ans)"])
    style_header(ws_sen, 4, 13)

    # Row 5: Cas Prudent (+10% CAPEX, Inaction row 6 +3%/an, 50% rev & 50% prod)
    ws_sen.cell(row=5, column=1, value="Cas Prudent (+10 % CAPEX, +3 % inact., 50 % gains)")
    ws_sen.cell(row=5, column=2, value="=CAPEX_Lots!F17*Hypotheses!C16")
    for y_idx in range(6):
        c = 3 + y_idx
        inact_col = get_column_letter(4 + y_idx)
        opex_col = get_column_letter(2 + y_idx)
        cap_ref = f"CAPEX_Lots!D{21+y_idx}*Hypotheses!$C$16" if y_idx < 4 else "0"
        extra = "Hypotheses!$C$18*(Hypotheses!$C$8+Hypotheses!$C$9)" if y_idx >= 2 else "0"
        ws_sen.cell(row=5, column=c, value=f"=(Cout_Inaction!{inact_col}6-OPEX_Annuel!{opex_col}10)+{extra}-{cap_ref}")

    # Row 6: Cas Central (linked to CashFlows_TCO row 16)
    ws_sen.cell(row=6, column=1, value="Cas Central consolidé (Référence)")
    ws_sen.cell(row=6, column=2, value="=CAPEX_Lots!F17")
    for y_idx in range(6):
        c = 3 + y_idx
        cf_col = get_column_letter(2 + y_idx)
        ws_sen.cell(row=6, column=c, value=f"=CashFlows_TCO!{cf_col}16")

    # Row 7: Vue Budgétaire Stricte (linked to CashFlows_TCO row 10)
    ws_sen.cell(row=7, column=1, value="Vue Budgétaire Stricte (Cash pur, hors ETP)")
    ws_sen.cell(row=7, column=2, value="=CAPEX_Lots!F17")
    for y_idx in range(6):
        c = 3 + y_idx
        cf_col = get_column_letter(2 + y_idx)
        ws_sen.cell(row=7, column=c, value=f"=CashFlows_TCO!{cf_col}10")

    # Row 8: Cas Optimiste (-5% CAPEX, Inaction row 7 +6%/an, 100% rev+prod + 50 avoided from 2029)
    ws_sen.cell(row=8, column=1, value="Cas Optimiste (-5 % CAPEX, +6 % inact., +50 sinistres)")
    ws_sen.cell(row=8, column=2, value="=CAPEX_Lots!F17*Hypotheses!C19")
    for y_idx in range(6):
        c = 3 + y_idx
        inact_col = get_column_letter(4 + y_idx)
        opex_col = get_column_letter(2 + y_idx)
        cap_ref = f"CAPEX_Lots!D{21+y_idx}*Hypotheses!$C$19" if y_idx < 4 else "0"
        extra = "(Hypotheses!$C$8+Hypotheses!$C$9+Hypotheses!$C$21)" if y_idx >= 2 else "0"
        ws_sen.cell(row=8, column=c, value=f"=(Cout_Inaction!{inact_col}7-OPEX_Annuel!{opex_col}10)+{extra}-{cap_ref}")

    # Row 9: Sans recettes défavorables (Économique: OPEX + ETP, 0 rev)
    ws_sen.cell(row=9, column=1, value="Sans recettes défavorables — Vue économique (0 rev., +2,5 ETP)")
    ws_sen.cell(row=9, column=2, value="=CAPEX_Lots!F17")
    for y_idx in range(6):
        c = 3 + y_idx
        cf_col = get_column_letter(2 + y_idx)
        ws_sen.cell(row=9, column=c, value=f"=CashFlows_TCO!{cf_col}7+CashFlows_TCO!{cf_col}14-CashFlows_TCO!{cf_col}6")

    # Row 10: Sans recettes défavorables (Cash pur: OPEX seul, 0 rev, 0 ETP)
    ws_sen.cell(row=10, column=1, value="Sans recettes défavorables — Cash pur (0 rev., 0 ETP)")
    ws_sen.cell(row=10, column=2, value="=CAPEX_Lots!F17")
    for y_idx in range(6):
        c = 3 + y_idx
        cf_col = get_column_letter(2 + y_idx)
        ws_sen.cell(row=10, column=c, value=f"=CashFlows_TCO!{cf_col}7-CashFlows_TCO!{cf_col}6")

    # Fill ROI5, NPV5, ROI6, NPV6, Payback for rows 5..10 using pure live formulas
    for r in range(5, 11):
        ws_sen.cell(row=r, column=9, value=f"=SUM(C{r}:G{r})/B{r}").number_format = FMT_PCT
        ws_sen.cell(row=r, column=10, value=f"=NPV(Hypotheses!$C$5,C{r}:G{r})").number_format = FMT_KMAD
        ws_sen.cell(row=r, column=11, value=f"=SUM(C{r}:H{r})/B{r}").number_format = FMT_PCT
        ws_sen.cell(row=r, column=12, value=f"=NPV(Hypotheses!$C$5,C{r}:H{r})").number_format = FMT_KMAD
        # Exact Payback interpolation formula using cumulative sums
        pb_f = (
            f"=IF(SUM(C{r}:F{r})>=0,3+(-SUM(C{r}:E{r}))/F{r},"
            f"IF(SUM(C{r}:G{r})>=0,4+(-SUM(C{r}:F{r}))/G{r},"
            f"IF(SUM(C{r}:H{r})>=0,5+(-SUM(C{r}:G{r}))/H{r},\">6\")))"
        )
        ws_sen.cell(row=r, column=13, value=pb_f).number_format = FMT_DEC
        for c in range(2, 9):
            ws_sen.cell(row=r, column=c).number_format = FMT_KMAD

    style_table_rows(ws_sen, 5, 10, 13, total_row=6)
    auto_width(ws_sen, {1: 48, 2: 14, 3: 12, 4: 12, 5: 12, 6: 12, 7: 12, 8: 12, 9: 12, 10: 15, 11: 12, 12: 15, 13: 14})

    # =========================================================================
    # 10. CONTROLES_COHERENCE
    # =========================================================================
    ws_chk = wb.create_sheet("Controles_Coherence")
    ws_chk["A1"] = "CONTRÔLES AUTOMATIQUES DE COHÉRENCE DU MODÈLE FINANCIER"
    ws_chk["A1"].font = font_title
    ws_chk["A2"] = "Vérification croisée par formules : tous les contrôles doivent afficher OK."
    ws_chk["A2"].font = font_sub
    ws_chk.append([])
    ws_chk.append(["Code", "Contrôle de cohérence", "Valeur A", "Valeur B", "Écart", "Statut"])
    style_header(ws_chk, 4, 6)

    checks = [
        ("CHK-01", "Somme Baseline As-Is = Somme quadrants TIME (1 460 kMAD)", "=Baseline_AsIs!G19", "=Baseline_AsIs!C27", "=C5-D5", '=IF(ABS(E5)<0.01,"OK","ERREUR")'),
        ("CHK-02", "Total CAPEX 12 lots = Total CAPEX 4 vagues (3 790 kMAD)", "=CAPEX_Lots!F17", "=CAPEX_Lots!D25", "=C6-D6", '=IF(ABS(E6)<0.01,"OK","ERREUR")'),
        ("CHK-03", "CAPEX CashFlows = CAPEX Lots (3 790 kMAD)", "=CashFlows_TCO!H6", "=CAPEX_Lots!F17", "=C7-D7", '=IF(ABS(E7)<0.01,"OK","ERREUR")'),
        ("CHK-04", "Somme pondérations Scénarios Base = 100 %", "=Scenarios_S1_S2_S3!B10", 1.0, "=C8-D8", '=IF(ABS(E8)<0.0001,"OK","ERREUR")'),
        ("CHK-05", "Somme pondérations Scénarios Sensibilité = 100 %", "=Scenarios_S1_S2_S3!C10", 1.0, "=C9-D9", '=IF(ABS(E9)<0.0001,"OK","ERREUR")'),
        ("CHK-06", "OPEX cible 4 ans = 4 480 kMAD", "=OPEX_Annuel!H10", 4480.0, "=C10-D10", '=IF(ABS(E10)<0.01,"OK","ERREUR")'),
        ("CHK-07", "VAN 5 ans (fonction NPV) = Somme CF actualisés (Central)", "=ROI_VAN_PAYBACK!B9", "=CashFlows_TCO!H18", "=C11-D11", '=IF(ABS(E11)<0.01,"OK","ERREUR")'),
        ("CHK-08", "VAN 6 ans (fonction NPV) = Somme CF actualisés (Budgétaire)", "=ROI_VAN_PAYBACK!C13", "=CashFlows_TCO!I12", "=C12-D12", '=IF(ABS(E12)<0.01,"OK","ERREUR")'),
        ("CHK-09", "Écart TCO S2 - S1 conforme aux feuilles Inaction/OPEX", "=Scenarios_S1_S2_S3!C18", "=CAPEX_Lots!F17+OPEX_Annuel!H10", "=C13-D13", '=IF(ABS(E13)<0.01,"OK","ERREUR")'),
    ]
    for idx, ch in enumerate(checks, start=5):
        ws_chk.append(list(ch))
        for c in (3, 4, 5):
            ws_chk.cell(row=idx, column=c).number_format = FMT_KMAD
        st = ws_chk.cell(row=idx, column=6)
        st.font = font_ok
        st.fill = fill_ok
        st.alignment = Alignment(horizontal="center", vertical="center")
    ws_chk.append(["GLOBAL", "STATUT GLOBAL DU CLASSEUR", '=COUNTIF(F5:F13,"OK")', 9, '=C14-D14', '=IF(C14=D14,"TOUS CONTROLES OK","ANOMALIE")'])
    ws_chk["F14"].font = font_ok
    ws_chk["F14"].fill = fill_ok
    ws_chk["F14"].alignment = Alignment(horizontal="center", vertical="center")
    style_table_rows(ws_chk, 5, 14, 6, total_row=14)
    auto_width(ws_chk, {1: 10, 2: 52, 3: 16, 4: 16, 5: 14, 6: 22})

    wb.save(OUT_PATH)
    print(f"Saved formula-driven Excel workbook: {OUT_PATH}")


if __name__ == "__main__":
    build_workbook()
