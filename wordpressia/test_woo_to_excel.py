from order_extractor import extract_order_data
from excel_writer import append_order_to_excel

# ⚠️ ADAPTE CE CHEMIN : mets le chemin de TON fichier Excel modèle
EXCEL_PATH = r"D:\Ent_Mi\Suivis achat ventes\VPC_2025_v0.2 TEST.xlsx"

# On crée une commande de test "à la main"
order_json = {
    "id": 1234,
    "date_created": "2024-03-12T10:15:00",
    "billing": {
        "first_name": "Jean",
        "last_name": "Dupont",
        "email": "jean.dupont@example.com",
        "country": "FR",
    },
    "total": "89.90",
    "line_items": [
        {
            "name": "Banc d’essai HO",
            "quantity": 1,
            "total": "59.90",
        },
        {
            "name": "Chariot N-Hoe",
            "quantity": 2,
            "total": "30.00",
        },
    ],
}

def main():
    # 1) On transforme la commande brute en structure propre
    order = extract_order_data(order_json)

    # 2) On l’ajoute dans le fichier Excel
    append_order_to_excel(EXCEL_PATH, order)

    print("✅ Ligne(s) ajoutée(s) dans Excel.")

if __name__ == "__main__":
    main()
