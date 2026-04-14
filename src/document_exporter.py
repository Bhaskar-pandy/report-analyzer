import io
import json
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether, Flowable, Image
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT

PAGE_W, PAGE_H = A4

# ── Palette ──────────────────────────────────────────────────────────────────
C_PRIMARY    = colors.HexColor("#1A1A2E")   # deep navy text
C_ACCENT     = colors.HexColor("#2563EB")   # blue accent
C_SURFACE    = colors.HexColor("#F8FAFC")   # light bg
C_BORDER     = colors.HexColor("#E2E8F0")   # subtle border
C_MUTED      = colors.HexColor("#64748B")   # muted text
C_WHITE      = colors.white

C_NORMAL_BG  = colors.HexColor("#F0FDF4")
C_NORMAL_TXT = colors.HexColor("#166534")
C_NORMAL_BD  = colors.HexColor("#BBF7D0")

C_LOW_BG     = colors.HexColor("#FFFBEB")
C_LOW_TXT    = colors.HexColor("#92400E")
C_LOW_BD     = colors.HexColor("#FDE68A")

C_HIGH_BG    = colors.HexColor("#FFF1F2")
C_HIGH_TXT   = colors.HexColor("#9F1239")
C_HIGH_BD    = colors.HexColor("#FECDD3")

C_INFO_BG    = colors.HexColor("#EFF6FF")
C_INFO_TXT   = colors.HexColor("#1E40AF")
C_INFO_BD    = colors.HexColor("#BFDBFE")

C_HEADER_BG  = colors.HexColor("#1E3A5F")
C_HEADER_TOP = colors.HexColor("#2563EB")

# ── Styles ────────────────────────────────────────────────────────────────────
def S(name, **kw):
    base = dict(fontName="Helvetica", fontSize=9, leading=13,
                textColor=C_PRIMARY, spaceBefore=0, spaceAfter=0)
    base.update(kw)
    return ParagraphStyle(name, **base)

st_body       = S("body")
st_muted      = S("muted", textColor=C_MUTED)
st_small      = S("small", fontSize=7.5, textColor=C_MUTED)
st_bold       = S("bold", fontName="Helvetica-Bold")
st_section    = S("section", fontName="Helvetica-Bold", fontSize=7,
                  textColor=C_ACCENT, spaceBefore=6,
                  letterSpacing=1.2)
st_h1         = S("h1", fontName="Helvetica-Bold", fontSize=18,
                  textColor=C_WHITE, leading=22)
st_h1sub      = S("h1sub", fontSize=9, textColor=colors.HexColor("#93C5FD"), leading=13)
st_label_w    = S("lw", fontSize=8, textColor=C_WHITE, fontName="Helvetica-Bold")
st_value_w    = S("vw", fontSize=9, textColor=C_WHITE)
st_imp        = S("imp", fontSize=8.5, textColor=C_PRIMARY, leading=14)
st_adv        = S("adv", fontSize=8.5, textColor=C_INFO_TXT, leading=14)
st_disc       = S("disc", fontSize=7, textColor=C_MUTED, alignment=TA_CENTER, leading=11)
st_th         = S("th", fontName="Helvetica-Bold", fontSize=7.5,
                  textColor=C_MUTED, letterSpacing=0.6)
st_td_name    = S("tdn", fontName="Helvetica-Bold", fontSize=8.5)
st_td         = S("td", fontSize=8.5)
st_td_note    = S("tdn2", fontSize=7.8, textColor=C_MUTED, leading=11)
st_right      = S("right", alignment=TA_RIGHT, fontSize=8.5)
st_center     = S("center", alignment=TA_CENTER)

# badge helper
def badge(text, bg, fg):
    return Paragraph(
        f'<font color="#{fg.hexval()[2:]}"><b>{text}</b></font>',
        ParagraphStyle("badge", fontName="Helvetica-Bold", fontSize=7.5,
                       textColor=fg, backColor=bg,
                       borderPadding=(2, 6, 2, 6), alignment=TA_CENTER,
                       borderRadius=8, leading=12)
    )

def status_badge(status):
    s = status.strip().upper()
    if s == "NORMAL":
        return badge("Normal", C_NORMAL_BG, C_NORMAL_TXT)
    elif s in ("LOW", "BORDERLINE LOW"):
        return badge("Low", C_LOW_BG, C_LOW_TXT)
    elif s in ("HIGH", "ELEVATED", "CRITICAL"):
        return badge("Elevated", C_HIGH_BG, C_HIGH_TXT)
    return badge(status, C_SURFACE, C_MUTED)

# ── Header (top banner) ───────────────────────────────────────────────────────
# ── Header (top banner) ───────────────────────────────────────────────────────
def build_header(patient):
    # ── Top Branding (Logo) ──────────────────────────────────────────────────
    logo_path = "/Users/bhaskarpandey/Downloads/med.png"
    try:
        # Adjusted height and width for a clean look
        logo = Image(logo_path, width=32*mm, height=11*mm, kind='proportional')
        logo.hAlign = 'LEFT'
    except:
        # Fallback if image not found
        logo = Paragraph("<b>CLINIQ</b>", S("fallback", fontSize=14, textColor=C_ACCENT))

    brand_cells = [
        [logo, Paragraph("Clinical Analysis Report", S("phr", alignment=TA_RIGHT, 
                                                  fontSize=12, textColor=C_PRIMARY, 
                                                  fontName="Helvetica-Bold", spaceBefore=12))]
    ]
    brand_tbl = Table(brand_cells, colWidths=["50%", "50%"])
    brand_tbl.setStyle(TableStyle([
        ("VALIGN",      (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING",  (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING",(0, 0), (-1, -1), 10),
    ]))

    # ── Patient Info Banner ──────────────────────────────────────────────────
    left_col = [
        Paragraph(patient.get("name", "Unknown"), st_h1),
        Spacer(1, 3),
        Paragraph(
            f'{patient.get("age", "")} &nbsp;·&nbsp; {patient.get("gender", "")} &nbsp;·&nbsp; ID: {patient.get("id", "")}',
            st_h1sub),
        Spacer(1, 3),
        Paragraph(f'Referred by: {patient.get("ref", "Self")}', st_h1sub),
    ]

    right_col = [
        Spacer(1, 2),
        Paragraph("Collected", st_label_w),
        Paragraph(patient.get("collected", ""), st_value_w),
        Spacer(1, 5),
        Paragraph("Reported", st_label_w),
        Paragraph(patient.get("reported", ""), st_value_w),
        Spacer(1, 8),
        Paragraph(
            f'<font color="#FCD34D"><b>⬤</b></font>  DRAFT REPORT',
            S("draft", fontSize=7.5, textColor=colors.HexColor("#FCD34D"),
              fontName="Helvetica-Bold")),
    ]

    tbl = Table([[left_col, right_col]], colWidths=["65%", "35%"])
    tbl.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1, -1), C_HEADER_BG),
        ("TOPPADDING",    (0, 0), (-1, -1), 14),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
        ("LEFTPADDING",   (0, 0), (0, -1), 18),
        ("RIGHTPADDING",  (-1,0), (-1, -1), 18),
        ("VALIGN",        (0, 0), (-1, -1), "TOP"),
        ("ALIGN",         (1, 0), (1, -1), "RIGHT"),
    ]))

    accent = Table([[""]], colWidths=["100%"], rowHeights=[4])
    accent.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), C_HEADER_TOP),
        ("LINEBELOW",  (0, 0), (-1, -1), 0, C_HEADER_TOP),
    ]))

    return [brand_tbl, accent, tbl]

# ── KPI strip ────────────────────────────────────────────────────────────────
def build_kpi(metrics):
    if not metrics:
        return Spacer(1, 1)
        
    cells = []
    # Avoid too many KPIs crunched together. Limit to 6
    for m in metrics[:6]:
        status_raw = m.get("status", "Normal").strip().capitalize()
        color = C_NORMAL_TXT if status_raw=="Normal" else C_LOW_TXT if status_raw=="Low" else C_HIGH_TXT
        bg    = C_NORMAL_BG  if status_raw=="Normal" else C_LOW_BG  if status_raw=="Low" else C_HIGH_BG
        cell  = [
            Paragraph(m.get("label", ""), S("kl", fontSize=7, textColor=C_MUTED)),
            Spacer(1, 2),
            Paragraph(f'<b>{m.get("value", "")}</b>', S("kv", fontSize=13, textColor=color, fontName="Helvetica-Bold")),
            Paragraph(m.get("unit", ""), S("ku", fontSize=7, textColor=color)),
        ]
        cells.append(cell)

    n = len(cells)
    if n == 0:
        return Spacer(1,1)
        
    tbl = Table([cells], colWidths=[f"{100/n}%" for _ in cells])
    tbl.setStyle(TableStyle([
        ("BACKGROUND",    (0,0),(-1,-1), C_SURFACE),
        ("TOPPADDING",    (0,0),(-1,-1), 8),
        ("BOTTOMPADDING", (0,0),(-1,-1), 8),
        ("LEFTPADDING",   (0,0),(-1,-1), 10),
        ("RIGHTPADDING",  (0,0),(-1,-1), 10),
        ("VALIGN",        (0,0),(-1,-1), "MIDDLE"),
        ("LINEAFTER",     (0,0),(-2,-1), 0.5, C_BORDER),
        ("BOX",           (0,0),(-1,-1), 0.5, C_BORDER),
        ("ROWBACKGROUNDS",(0,0),(-1,-1), [C_SURFACE]),
    ]))
    return tbl

def section_label(text):
    return Paragraph(text.upper(), st_section)

# ── Lab table ───────────────────────────────────────────────────────────
def build_lab_table(rows):
    if not rows:
        return Spacer(1, 1)
        
    header = [
        Paragraph("Test", st_th),
        Paragraph("Result", st_th),
        Paragraph("Reference", st_th),
        Paragraph("Status", st_th),
        Paragraph("Clinical note", st_th),
    ]
    data = [header]
    for r in rows:
        data.append([
            Paragraph(r.get("test", ""), st_td_name),
            Paragraph(r.get("result", ""), st_td),
            Paragraph(r.get("ref", ""), S("ref", fontSize=8.5, textColor=C_MUTED)),
            status_badge(r.get("status", "Unknown")),
            Paragraph(r.get("note", ""), st_td_note),
        ])

    tbl = Table(data, colWidths=["24%","14%","14%","12%","36%"], repeatRows=1)
    row_bg = []
    for i in range(1, len(data)):
        status = rows[i-1].get("status", "").strip().upper()
        bg = C_LOW_BG if status == "LOW" else C_HIGH_BG if status in ("HIGH","ELEVATED", "CRITICAL") else C_WHITE
        if bg != C_WHITE:
            row_bg.append(("BACKGROUND", (0,i),(-1,i), bg))

    style = [
        ("BACKGROUND",    (0,0),(-1,0),  C_SURFACE),
        ("LINEBELOW",     (0,0),(-1,0),  0.5, C_BORDER),
        ("LINEBELOW",     (0,1),(-1,-1), 0.3, C_BORDER),
        ("BOX",           (0,0),(-1,-1), 0.5, C_BORDER),
        ("TOPPADDING",    (0,0),(-1,-1), 5),
        ("BOTTOMPADDING", (0,0),(-1,-1), 5),
        ("LEFTPADDING",   (0,0),(-1,-1), 8),
        ("RIGHTPADDING",  (0,0),(-1,-1), 8),
        ("VALIGN",        (0,0),(-1,-1), "MIDDLE"),
        ("ROWBACKGROUNDS",(0,1),(-1,-1), [C_WHITE, C_SURFACE]),
    ] + row_bg
    tbl.setStyle(TableStyle(style))
    return tbl

# ── Findings + Risk ───────────────────────────────────────────────────────────
def build_findings_risk(findings, risks):
    if not findings:
        findings = [{"title": "No findings", "desc": ""}]
    if not risks:
        risks = [{"label": "Status", "value": "Not assessed"}]
        
    # findings
    f_rows = [[
        Paragraph("●", S("icon", fontSize=9, textColor=C_LOW_TXT)),
        [Paragraph(f.get("title", ""), S("ft", fontName="Helvetica-Bold", fontSize=8.5)),
         Paragraph(f.get("desc", ""), st_td_note)]
    ] for f in findings]

    f_inner = Table(f_rows, colWidths=[12, "*"])
    f_inner.setStyle(TableStyle([
        ("VALIGN",       (0,0),(-1,-1), "TOP"),
        ("TOPPADDING",   (0,0),(-1,-1), 4),
        ("BOTTOMPADDING",(0,0),(-1,-1), 4),
        ("LEFTPADDING",  (0,0),(-1,-1), 0),
        ("RIGHTPADDING", (0,0),(-1,-1), 0),
        ("LINEBELOW",    (0,0),(-1,-2), 0.3, C_BORDER),
    ]))
    f_box = Table([[f_inner]], colWidths=["100%"])
    f_box.setStyle(TableStyle([
        ("BOX",          (0,0),(-1,-1), 0.5, C_BORDER),
        ("BACKGROUND",   (0,0),(-1,-1), C_WHITE),
        ("TOPPADDING",   (0,0),(-1,-1), 8),
        ("BOTTOMPADDING",(0,0),(-1,-1), 8),
        ("LEFTPADDING",  (0,0),(-1,-1), 10),
        ("RIGHTPADDING", (0,0),(-1,-1), 10),
    ]))

    # risks logic, split risks into 2 columns if sufficient
    half = len(risks) // 2 + len(risks) % 2
    part1_risks = risks[:half]
    part2_risks = risks[half:] if half < len(risks) else []
    
    col1_cells = [[
        Paragraph(r.get("label", ""), S("rl", fontSize=7, textColor=C_MUTED)),
        Paragraph(r.get("value", "Not assessed"), S("rv", fontSize=8.5, fontName="Helvetica-Bold",
            textColor=C_MUTED if "Not assessed" in r.get("value", "") else C_PRIMARY))
    ] for r in part1_risks]
    
    col2_cells = [[
        Paragraph(r.get("label", ""), S("rl2", fontSize=7, textColor=C_MUTED)),
        Paragraph(r.get("value", "Not assessed"), S("rv2", fontSize=8.5, fontName="Helvetica-Bold",
            textColor=C_MUTED if "Not assessed" in r.get("value", "") else C_PRIMARY))
    ] for r in part2_risks]
    
    if len(col1_cells) > len(col2_cells):
        col2_cells.append([Paragraph("", st_muted), Paragraph("", st_muted)])
        
    r_cells = [list(a) + list(b) for a, b in zip(col1_cells, col2_cells if col2_cells else [[]*len(col1_cells)])]
    if len(col1_cells) == 0:
        r_cells = [[Paragraph("", st_muted)]]
        
    r_inner = Table(r_cells, colWidths=["50%","50%"] if col2_cells else ["100%"])
    r_inner.setStyle(TableStyle([
        ("TOPPADDING",   (0,0),(-1,-1), 5),
        ("BOTTOMPADDING",(0,0),(-1,-1), 5),
        ("LEFTPADDING",  (0,0),(-1,-1), 0),
        ("RIGHTPADDING", (0,0),(-1,-1), 0),
        ("LINEBETWEEN",  (0,0),(0,-1),  0.3, C_BORDER) if col2_cells else ("VALIGN",(0,0),(0,0),"TOP"),
        ("LINEBELOW",    (0,0),(-1,-2), 0.3, C_BORDER),
        ("VALIGN",       (0,0),(-1,-1), "TOP"),
        ("BACKGROUND",   (0,0),(-1,-1), C_SURFACE),
    ]))
    
    r_box = Table([[r_inner]], colWidths=["100%"])
    r_box.setStyle(TableStyle([
        ("BOX",          (0,0),(-1,-1), 0.5, C_BORDER),
        ("TOPPADDING",   (0,0),(-1,-1), 8),
        ("BOTTOMPADDING",(0,0),(-1,-1), 8),
        ("LEFTPADDING",  (0,0),(-1,-1), 10),
        ("RIGHTPADDING", (0,0),(-1,-1), 10),
    ]))

    outer = Table([[
        [section_label("Significant Findings"), Spacer(1,5), f_box],
        [section_label("Risk Assessment"),      Spacer(1,5), r_box],
    ]], colWidths=["55%","45%"], rowHeights=None)
    outer.setStyle(TableStyle([
        ("VALIGN",       (0,0),(-1,-1), "TOP"),
        ("LEFTPADDING",  (0,0),(-1,-1), 0),
        ("RIGHTPADDING", (0,0),(0,-1),  8),
        ("RIGHTPADDING", (1,0),(1,-1),  0),
        ("TOPPADDING",   (0,0),(-1,-1), 0),
        ("BOTTOMPADDING",(0,0),(-1,-1), 0),
    ]))
    return outer

def build_impression(text):
    inner = Table([[Paragraph(text, st_imp)]], colWidths=["100%"])
    inner.setStyle(TableStyle([
        ("BOX",          (0,0),(-1,-1), 0.5, C_BORDER),
        ("LEFTBORDER",   (0,0),(0,-1), 3, C_ACCENT),
        ("BACKGROUND",   (0,0),(-1,-1), C_WHITE),
        ("TOPPADDING",   (0,0),(-1,-1), 10),
        ("BOTTOMPADDING",(0,0),(-1,-1), 10),
        ("LEFTPADDING",  (0,0),(-1,-1), 12),
        ("RIGHTPADDING", (0,0),(-1,-1), 12),
        ("LINEBEFORE",   (0,0),(0,-1), 3, C_ACCENT),
    ]))
    return inner

def build_advisory(items):
    if not items:
        return Spacer(1,1)
    rows = [[
        Paragraph(f"{i+1}.", S("anum", fontName="Helvetica-Bold", fontSize=8.5,
                               textColor=C_INFO_TXT)),
        Paragraph(item, st_adv)
    ] for i, item in enumerate(items)]
    inner = Table(rows, colWidths=[16, "*"])
    inner.setStyle(TableStyle([
        ("VALIGN",       (0,0),(-1,-1), "TOP"),
        ("TOPPADDING",   (0,0),(-1,-1), 4),
        ("BOTTOMPADDING",(0,0),(-1,-1), 4),
        ("LEFTPADDING",  (0,0),(-1,-1), 0),
        ("RIGHTPADDING", (0,0),(-1,-1), 0),
        ("LINEBELOW",    (0,0),(-1,-2), 0.3, C_INFO_BD),
    ]))
    box = Table([[inner]], colWidths=["100%"])
    box.setStyle(TableStyle([
        ("BOX",          (0,0),(-1,-1), 0.5, C_INFO_BD),
        ("BACKGROUND",   (0,0),(-1,-1), C_INFO_BG),
        ("TOPPADDING",   (0,0),(-1,-1), 10),
        ("BOTTOMPADDING",(0,0),(-1,-1), 10),
        ("LEFTPADDING",  (0,0),(-1,-1), 12),
        ("RIGHTPADDING", (0,0),(-1,-1), 12),
    ]))
    return box

def on_page(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setStrokeColor(C_BORDER)
    canvas.setLineWidth(0.5)
    canvas.line(18*mm, 14*mm, w - 18*mm, 14*mm)
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(C_MUTED)
    canvas.drawString(18*mm, 10*mm, "CliniQ AI Health Engine · Automated Clinical Document Analysis")
    canvas.drawRightString(w - 18*mm, 10*mm, f"Page {doc.page}")
    canvas.restoreState()


# ── External Interface ────────────────────────────────────────────────────────
def create_pdf_report(report_data):
    """
    Takes parsed JSON dict (report_data), runs through ReportLab
    and returns bytes stream for the file.
    """
    req_io = io.BytesIO()
    doc = SimpleDocTemplate(
        req_io, pagesize=A4,
        leftMargin=18*mm, rightMargin=18*mm,
        topMargin=12*mm, bottomMargin=22*mm,
    )

    SP = lambda n=6: Spacer(1, n)
    story = []

    # Safe gets
    patient = report_data.get("patient", {})
    kpis = report_data.get("kpi_metrics", [])
    panels = report_data.get("panels", [])
    findings = report_data.get("findings", [])
    risks = report_data.get("risks", [])
    impression = report_data.get("impression", "No clinical impression provided.")
    advisory = report_data.get("advisory", [])

    # Header
    for el in build_header(patient):
        story.append(el)
    story.append(SP(10))

    # KPI strip
    if kpis:
        story.append(build_kpi(kpis))
        story.append(SP(12))

    # Dynamic Panels (CBC, CRP, etc.)
    for panel in panels:
        title = panel.get("name", "Lab Test")
        rows = panel.get("rows", [])
        if rows:
            story.append(section_label(f"{title}"))
            story.append(SP(5))
            story.append(build_lab_table(rows))
            story.append(SP(12))

    # Findings + Risk
    story.append(build_findings_risk(findings, risks))
    story.append(SP(12))

    # Impression
    story.append(section_label("Clinical Impression"))
    story.append(SP(5))
    story.append(build_impression(impression))
    story.append(SP(12))

    # Advisory
    if advisory:
        story.append(section_label("Advisory"))
        story.append(SP(5))
        story.append(build_advisory(advisory))
        story.append(SP(14))

    # Disclaimer
    disclaimer = (
        "This report is an AI-assisted clinical summary for informational purposes only. "
        "All clinical decisions must be made by a qualified and licensed medical professional. "
        "This document is not valid for medico-legal purposes.  ·  Status: DRAFT"
    )
    story.append(HRFlowable(width="100%", thickness=0.5, color=C_BORDER))
    story.append(SP(6))
    story.append(Paragraph(disclaimer, st_disc))

    # Build
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    
    return req_io.getvalue()


# Re-implement docx dynamically or ignore since the user explicitly only requested PDF via reportlab in exact design.
# If they asked for DOCX we can either extract text from JSON or just output JSON directly.
# Since user asked to remove format selector earlier, I don't need docx.
