from skills.woocommerce_skill import WooCommerceSkill

woo = WooCommerceSkill()
print(woo.execute("top produits vendus"))
print(woo.execute("produits en rupture"))
print(woo.execute("liste des commandes"))
