class Router:
    """
    Router simple : associe un nom de skill à une instance de skill.
    """

    def __init__(self):
        self.skills = {}

    def register_skill(self, name, skill_class):
        """
        Enregistre un skill sous un nom.
        Exemple : router.register_skill("gutenberg", GutenbergSkill)
        """
        self.skills[name] = skill_class()

    def run(self, skill_name, prompt):
        """
        Exécute le skill demandé.
        """
        if skill_name not in self.skills:
            raise ValueError(f"Skill '{skill_name}' non trouvé")

        return self.skills[skill_name].run(prompt)
