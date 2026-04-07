from openpyxl import load_workbook
from datetime import datetime

# Correspondance numéro → nom d’onglet
MOIS_MAP = {
    "01": "jan",
    "02": "fev",
    "03": "mar",
    "04": "avr",
    "05": "mai",
    "06": "jun",
    "07": "jul",
    "08": "aou",
    "09": "sep",
    "10": "oct",
    "11": "nov",
    "12": "dec",
}


def append_order_to_excel(filepath: str, order: dict):
    from openpyxl import load_workbook
    from datetime import datetime

    wb = load_workbook(filepath)

    # Conversion date WooCommerce → datetime Python
    date_obj = datetime.fromisoformat(order["date"].replace("Z", ""))
    mois_num = date_obj.strftime("%m")

    MOIS_MAP = {
        "01": "jan", "02": "fev", "03": "mar", "04": "avr",
        "05": "mai", "06": "jun", "07": "jul", "08": "aou",
        "09": "sep", "10": "oct", "11": "nov", "12": "dec",
    }

    onglet = MOIS_MAP[mois_num]
    ws = wb[onglet]

    # 🔥 Trouver la première ligne vide (colonne A vide)
    row = 2  # ligne 2 = première ligne possible sous les titres
    while ws.cell(row=row, column=1).value not in (None, ""):
        row += 1

    # 🔥 Écriture des items
    for item in order["items"]:
        ws.cell(row=row, column=1, value=date_obj.strftime("%d/%m/%Y"))
        ws.cell(row=row, column=2, value="WooCommerce")
        ws.cell(row=row, column=3, value="")
        ws.cell(row=row, column=4, value=order["billing_name"])
        ws.cell(row=row, column=5, value=order["country"])
        ws.cell(row=row, column=6, value=item["product_name"])
        ws.cell(row=row, column=7, value=item["scale"])
        ws.cell(row=row, column=8, value=item["qt_banc"])
        ws.cell(row=row, column=9, value=item["qt_chariot"])
        ws.cell(row=row, column=10, value=item["line_total"])
        ws.cell(row=row, column=11, value=order["percu"])

        # Colonnes restantes vides
        for col in range(12, 19):
            ws.cell(row=row, column=col, value="")

        row += 1  # ligne suivante pour le prochain item

    wb.save(filepath)
