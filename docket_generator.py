from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import os

def generate_docket(data):
    wb = Workbook()
    ws = wb.active
    ws.title = "Docket"

    # ---------------- STYLES ----------------
    bold = Font(bold=True)
    center = Alignment(horizontal="center", vertical="center", wrap_text=True)

    thin = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )

    no_border = Border(left=None, right=None, top=None, bottom=None)

    def safe(val):
        return val if val not in [None, ""] else "N/A"

    # ---------------- HEADER ----------------
    for r in range(1, 4):
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=15)

    headers_text = [
        "Dr. D. Y. Patil Pratishthan's",
        "D.Y. Patil College of Engineering, Akurdi, Pune",
        "Department: AI & DS | Post: Assistant Professor"
    ]

    for i, text in enumerate(headers_text, start=1):
        cell = ws[f"A{i}"]
        cell.value = text
        cell.font = bold
        cell.alignment = center

    # ---------------- TABLE HEADERS ----------------
    headers = [
        "Sr No", "Name", "Email", "DOB", "Category",
        "Qualification", "Year", "CGPA",
        "Passing", "University",
        "Salary", "Technical Exp",
        "Industry Exp", "Total Exp",
        "Relation"
    ]

    for col, header in enumerate(headers, start=1):
        cell = ws.cell(row=5, column=col)
        cell.value = header
        cell.font = bold
        cell.alignment = center
        cell.border = thin

    # ---------------- DATA ----------------
    years = [
        ("FE", data.get("fe_cgpa")),
        ("SE", data.get("se_cgpa")),
        ("TE", data.get("te_cgpa")),
        ("BE", data.get("be_cgpa"))
    ]

    start_row = 6

    # 🔥 SR NO (MERGED)
    ws.merge_cells(start_row=start_row, end_row=start_row+3, start_column=1, end_column=1)
    sr_cell = ws.cell(row=start_row, column=1)
    sr_cell.value = 1
    sr_cell.alignment = center

    # YEAR + CGPA
    for i, (year, cgpa) in enumerate(years):
        row = start_row + i

        ws.cell(row=row, column=7).value = year
        ws.cell(row=row, column=7).alignment = center

        ws.cell(row=row, column=8).value = safe(cgpa)
        ws.cell(row=row, column=8).alignment = center

    # ---------------- MERGED COMMON FIELDS ----------------
    merge_fields = {
        2: safe(data.get("name")),
        3: safe(data.get("email")),
        4: safe(data.get("dob")),
        5: safe(data.get("category")),
        6: safe(data.get("qualification")),
        9: safe(data.get("passing")),
        10: safe(data.get("college")),
        11: safe(data.get("salary")),
        12: safe(data.get("tech_exp")),
        13: safe(data.get("ind_exp")),
        14: safe(data.get("total_exp")),
        15: safe(data.get("relation"))
    }

    for col, value in merge_fields.items():
        ws.merge_cells(start_row=start_row, end_row=start_row+3, start_column=col, end_column=col)
        cell = ws.cell(row=start_row, column=col)
        cell.value = value
        cell.alignment = center

    # ---------------- APPLY TABLE BORDER ----------------
    for row in ws.iter_rows(min_row=5, max_row=start_row+3, min_col=1, max_col=15):
        for cell in row:
            cell.border = thin
            cell.alignment = center

    # ---------------- COLUMN WIDTH ----------------
    for col in range(1, ws.max_column + 1):
        ws.column_dimensions[get_column_letter(col)].width = 20

    # ---------------- FOOTER ----------------
    footer_row = start_row + len(years) + 3

    footer = [
        ("HEAD OF DEPARTMENT", "Dr. Vinayak Kottawar"),
        ("REGISTRAR", "Mr. Prashant Bhalerao"),
        ("SUBJECT EXPERT", "External Expert"),
        ("VICE PRINCIPAL", "Dr. S. S. Sarnobat"),
        ("PRINCIPAL", "Dr. Mrs. P. Malathi"),
        ("CAMPUS HR", "HR Name"),
        ("CAMPUS DIRECTOR", "Director Name"),
        ("TRUSTEE", "Trustee Name")
    ]

    col = 1
    for post, name in footer:

        # POST
        ws.merge_cells(start_row=footer_row, start_column=col, end_row=footer_row, end_column=col+1)
        post_cell = ws.cell(row=footer_row, column=col)
        post_cell.value = post
        post_cell.font = bold
        post_cell.alignment = center
        post_cell.border = no_border

        # NAME
        ws.merge_cells(start_row=footer_row+1, start_column=col, end_row=footer_row+1, end_column=col+1)
        name_cell = ws.cell(row=footer_row+1, column=col)
        name_cell.value = name
        name_cell.alignment = center
        name_cell.border = no_border

        col += 2

    # ---------------- SAVE ----------------
    os.makedirs("outputs", exist_ok=True)

    filename = safe(data.get("name")).replace(" ", "_")
    path = f"outputs/{filename}_docket.xlsx"

    wb.save(path)

    return path