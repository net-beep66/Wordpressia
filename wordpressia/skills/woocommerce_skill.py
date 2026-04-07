from wordpressia.skills.base_skill import BaseSkill
from wordpressia.services.woocommerce_api import WooCommerceAPI

class WooCommerceSkill(BaseSkill):
    def __init__(self):
        self.api = WooCommerceAPI()

    def run(self, command: str):
        command = command.lower()

        # Montant dernière commande
        if "montant" in command or "total" in command or "dernière commande" in command:
            return self.get_last_order_amount()

        # Sinon fallback vers l'ancien comportement
        return self.execute(command)

    def execute(self, command: str):
        command = command.lower()

        if "best" in command or "vendu" in command or "top" in command:
            return self.get_best_sellers()

        if "rupture" in command or "stock" in command:
            return self.get_out_of_stock()

        if "commande" in command:
            return self.get_orders()

        if "client" in command:
            return self.get_customers()

        return "Je ne comprends pas encore cette demande WooCommerce."

    # --- Fonctions WooCommerce ---

    def get_last_order_amount(self):
        orders = self.api.get_orders({"per_page": 1, "orderby": "date", "order": "desc"})
        if not orders:
            return "Aucune commande trouvée."

        last = orders[0]
        total = last.get("total", "0.00")
        currency = last.get("currency_symbol", "€")

        return f"Le montant de la dernière commande est {total}{currency}"

    def get_best_sellers(self):
        return self.api.get_reports("top_sellers")

    def get_out_of_stock(self):
        return self.api.get_products({"stock_status": "outofstock"})

    def get_orders(self):
        return self.api.get_orders({"per_page": 20})

    def get_customers(self):
        return self.api.get_customers({"per_page": 20})
