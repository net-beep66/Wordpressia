from wordpressia.services.wordpress_api import WordPressAPI
from wordpressia.services.woocommerce_api import WooCommerceAPI
from wordpressia.services.mysql_service import MySQLService


class BaseSkill:
    """
    Classe de base pour tous les skills.
    Fournit l'accès aux services :
      - WordPressAPI
      - WooCommerceAPI
      - MySQLService
    """

    name = "base"

    def __init__(self) -> None:
        self.wp = WordPressAPI()
        self.wc = WooCommerceAPI()
        self.db = MySQLService()

    def run(self, prompt: str):
        """
        Méthode à surcharger dans chaque skill concret.
        """
        raise NotImplementedError("Skill must implement run()")
