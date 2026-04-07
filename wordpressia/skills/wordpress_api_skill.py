from wordpressia.skills.base_skill import BaseSkill


class WordPressAPISkill(BaseSkill):
    """
    Skill permettant d'appeler directement WordPressAPI
    pour effectuer des actions simples (ex: créer une page).
    """

    name = "wpapi"

    def __init__(self):
        super().__init__()

    def run(self, prompt: str) -> dict:
        """
        Exemple : créer une page WordPress avec le contenu du prompt.
        """
        title = "Page générée via WordPressAPISkill"
        content = prompt

        page = self.wp.create_page(title, content)

        return {
            "status": "success",
            "page_id": page.get("id"),
            "link": page.get("link"),
            "title": page.get("title", {}).get("rendered"),
        }
