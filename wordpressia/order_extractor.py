from typing import Dict, Any

# Conversion ISO → nom complet du pays
COUNTRY_MAP = {
    "FR": "France",
    "BE": "Belgique",
    "CH": "Suisse",
    "DE": "Allemagne",
    "AT": "Autriche",
    "IT": "Italie",
    "ES": "Espagne",
    "PT": "Portugal",
    "NL": "Pays-Bas",
    "LU": "Luxembourg",
    "SE": "Suède",
    "NO": "Norvège",
    "DK": "Danemark",
    "FI": "Finlande",
    "GB": "Royaume-Uni",
    "IE": "Irlande",
    "US": "États-Unis",
    "CA": "Canada",
}


def detect_product_type(product_name: str) -> str:
    """
    Détecte automatiquement si un produit est un banc ou un chariot.
    Retourne : "banc", "chariot" ou "inconnu".
    """
    name = product_name.lower()

    banc_keywords = ["banc", "bench", "test"]
    chariot_keywords = ["chariot", "cart", "wagon", "hoe", "hom"]

    if any(k in name for k in banc_keywords):
        return "banc"

    if any(k in name for k in chariot_keywords):
        return "chariot"

    return "inconnu"


def detect_scale(product_name: str) -> str:
    """
    Détecte automatiquement l'échelle du produit (HO, HOm, N-Hoe, N, O…)
    """
    name = product_name.lower()

    # HO
    if "ho" in name or "h0" in name or "1/87" in name:
        return "HO"

    # HOm
    if "hom" in name or "ho m" in name or "1/87m" in name:
        return "HOm"

    # N-Hoe
    if "n-hoe" in name or "n hoe" in name or "nhoe" in name:
        return "N-Hoe"

    # N
    if " n " in name or name.startswith("n ") or "1/160" in name:
        return "N"

    # O
    if " o " in name or name.startswith("o ") or "1/43" in name:
        return "O"

    return "Inconnue"


def extract_order_data(order_json: Dict[str, Any]) -> Dict[str, Any]:
    """
    Transforme une commande WooCommerce brute en un dictionnaire propre
    et exploitable pour l’écriture dans Excel.
    """

    # Pays en toutes lettres
    country_code = order_json["billing"]["country"]
    country_name = COUNTRY_MAP.get(country_code, country_code)

    # Montant perçu = total de la commande
    montant_percu = order_json["total"]

    # Extraction des items + détection banc/chariot + scale + quantités
    items = []
    for item in order_json.get("line_items", []):
        product_type = detect_product_type(item["name"])
        scale = detect_scale(item["name"])

        qty = item["quantity"]

        qt_banc = qty if product_type == "banc" else 0
        qt_chariot = qty if product_type == "chariot" else 0

        items.append({
            "product_name": item["name"],
            "quantity": qty,
            "line_total": item["total"],
            "product_type": product_type,
            "scale": scale,
            "qt_banc": qt_banc,
            "qt_chariot": qt_chariot,
        })

    # Structure finale
    return {
        "order_id": order_json["id"],
        "date": order_json["date_created"],
        "billing_name": (
            order_json["billing"]["first_name"] + " " + order_json["billing"]["last_name"]
        ).strip(),
        "billing_email": order_json["billing"]["email"],
        "country": country_name,
        "total": order_json["total"],
        "percu": montant_percu,
        "items": items,
    }
