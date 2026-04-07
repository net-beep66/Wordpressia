from services.woocommerce_api import WooCommerceAPI

def main():
    wc = WooCommerceAPI()

    print("=== Produits ===")
    products = wc.get_products({"per_page": 5})
    print(products)

    print("\n=== Commandes ===")
    orders = wc.get_orders({"per_page": 5})
    print(orders)

if __name__ == "__main__":
    main()
