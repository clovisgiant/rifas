from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.worksheet.page import PageMargins

OUT = Path(__file__).resolve().parents[1] / "outputs" / "cartelas-rifa-cores.xlsx"

rows = [
    ["Maria", "Bárbara", "Cláudia", "Regiane", "Luana"],
    ["Fernanda", "Anne", "Daniela", "Sandra", "Beatriz"],
    ["Marisa", "Ester", "Sara", "Mayara", "Tereza"],
    ["Solange", "Ângela", "Mavi", "Maite", "Dalila"],
    ["Ariane", "Cristina", "Débora", "Bruna", "Stefany"],
    ["Tayna", "Simone", "Helena", "Valquíria", "Andréa"],
    ["Fabiane", "Elaine", "Roberta", "Glória", "Suzana"],
    ["Adriana", "Serena", "Liz", "Juliana", "Kátia"],
    ["Lavínia", "Vanessa", "Letícia", "Marta", "Paula"],
    ["Marcela", "Olívia", "Joana", "Tatiane", "Fátima"],
    ["Rosemeire", "Denise", "Elizabeth", "Janaína", "Regina"],
    ["Celeste", "Aurora", "Rosângela", "Mariana", "Giovana"],
    ["Mônica", "Sofia", "Júlia", "Raquel", "Virgínia"],
    ["Camila", "Roseli", "Valéria", "Adriele", "Aline"],
    ["Michele", "Sheila", "Cleuza", "Antônia", "Yasmin"],
    ["Larissa", "Miriam", "Luna", "Norma", "Luciana"],
    ["Alessandra", "Clarice", "Sônia", "Dirce", "Isabela"],
    ["Jaqueline", "Laís", "Eduarda", "Patrícia", "Gabriela"],
    ["Rafaela", "Márcia", "Rosana", "Silvana", "Neuza"],
    ["Carla", "Flávia", "Renata", "Jéssica", "Joyce"],
]

themes = [
    ("Verde", "2E7D32", "EDF5EC"),
    ("Azul", "1976D2", "EAF3F9"),
    ("Cinza", "77717D", "F0EFF1"),
]

wb = Workbook()
wb.remove(wb.active)
wb.properties.title = "Cartelas de rifa por cor"
wb.properties.subject = "Três cartelas com 100 nomes cada"

thin = Side(style="thin", color="8B9299")
medium = Side(style="medium", color="6D747B")

for color_name, accent, pale in themes:
    ws = wb.create_sheet(color_name)
    ws.sheet_view.showGridLines = False
    ws.sheet_properties.tabColor = accent

    ws["A1"] = f"CARTELA DA SORTE | {color_name.upper()}"
    ws["A1"].font = Font(name="Arial", size=16, bold=True, color=accent)
    ws["A2"] = "Rifa de 100 nomes · 20 linhas × 5 colunas"
    ws["A2"].font = Font(name="Arial", size=10, italic=True, color="555555")

    headers = ["Linha", "Coluna 1", "Coluna 2", "Coluna 3", "Coluna 4", "Coluna 5"]
    for col, label in enumerate(headers, start=1):
        cell = ws.cell(row=4, column=col, value=label)
        cell.fill = PatternFill("solid", fgColor=accent)
        cell.font = Font(name="Arial", size=10, bold=True, color="FFFFFF")
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = Border(top=medium, bottom=medium, left=thin, right=thin)

    for idx, names in enumerate(rows, start=1):
        excel_row = idx + 4
        ncell = ws.cell(row=excel_row, column=1, value=idx)
        ncell.fill = PatternFill("solid", fgColor=pale)
        ncell.font = Font(name="Arial", size=10, bold=True, color=accent)
        ncell.alignment = Alignment(horizontal="center", vertical="center")
        ncell.border = Border(top=thin, bottom=thin, left=medium, right=thin)

        for col, name in enumerate(names, start=2):
            cell = ws.cell(row=excel_row, column=col, value=name)
            cell.fill = PatternFill("solid", fgColor=pale)
            cell.font = Font(name="Arial", size=12, color="202124")
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.border = Border(top=thin, bottom=thin, left=thin, right=thin)

    for col, width in {"A": 8, "B": 19, "C": 19, "D": 19, "E": 19, "F": 19}.items():
        ws.column_dimensions[col].width = width
    ws.row_dimensions[1].height = 25
    ws.row_dimensions[2].height = 18
    ws.row_dimensions[4].height = 23
    for r in range(5, 25):
        ws.row_dimensions[r].height = 28

    ws.freeze_panes = "B5"
    ws.print_area = "A1:F24"
    ws.print_title_rows = "1:4"
    ws.page_setup.orientation = "portrait"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins = PageMargins(left=0.25, right=0.25, top=0.35, bottom=0.35, header=0.15, footer=0.15)
    ws.print_options.horizontalCentered = True

OUT.parent.mkdir(parents=True, exist_ok=True)
wb.save(OUT)

# Reopen the finished workbook and verify sheet names, dimensions, and sampled names.
check = load_workbook(OUT, read_only=True, data_only=True)
assert check.sheetnames == ["Verde", "Azul", "Cinza"]
for ws in check.worksheets:
    assert ws.max_row == 24 and ws.max_column == 6
    assert ws["B5"].value == "Maria" and ws["F24"].value == "Joyce"
print(f"Saved {OUT} with {len(check.sheetnames)} color sheets and 100 names per sheet.")
