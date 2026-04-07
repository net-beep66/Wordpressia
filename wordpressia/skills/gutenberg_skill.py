from wordpressia.skills.base_skill import BaseSkill


class GutenbergSkill(BaseSkill):
    """
    Skill responsable de la création de pages WordPress via Gutenberg.
    Utilise WordPressAPI via BaseSkill.
    """

    name = "gutenberg"

    def __init__(self) -> None:
        super().__init__()

    def run(self, prompt: str) -> dict:
        """
        Crée une page WordPress dont le contenu est basé sur le prompt.
        """
        title = "Page générée par WordPressIA"
        content = prompt

        page = self.wp.create_page(title, content)

        return {
            "status": "success",
            "page_id": page.get("id"),
            "link": page.get("link"),
            "title": page.get("title", {}).get("rendered"),
        }
