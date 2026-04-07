from wordpressia.router.router import Router

# Import des skills harmonisés
from wordpressia.skills.gutenberg_skill import GutenbergSkill
from wordpressia.skills.wordpress_api_skill import WordPressAPISkill
# from wordpressia.skills.woocommerce_skill import WooCommerceSkill  # on activera plus tard
# from wordpressia.skills.sql_skill import SQLSkill  # on activera plus tard


def run_agent(prompt: str):
    """
    Fonction principale appelée par l'API FastAPI.
    Elle choisit quel skill utiliser selon le prompt.
    """

    router = Router()

    # Enregistrement des skills disponibles
    router.register_skill("gutenberg", GutenbergSkill)
    router.register_skill("wpapi", WordPressAPISkill)
    # router.register_skill("woo", WooCommerceSkill)
    # router.register_skill("sql", SQLSkill)

    # --- ROUTAGE AUTOMATIQUE SELON LE PROMPT ---

    # Skill WordPress API direct
    if prompt.startswith("wp:"):
        return router.run("wpapi", prompt[3:].strip())

    # Skill Gutenberg (par défaut)
    return router.run("gutenberg", prompt)
