from services.woocommerce_api import WooCommerceAPI
from services.order_extractor import extract_order_data

wc = WooCommerceAPI()

# Mets ici un ID de commande qui fonctionne, par exemple 6552
order_json = wc.get_order_by_id(6551)

order = extract_order_data(order_json)
print(order)