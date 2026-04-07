import subprocess

class WordPressSecuritySkill:
    def run(self, query):
        """
        Skill d'analyse de sécurité WordPress.
        Le paramètre 'query' peut être :
        - une description du site
        - une liste de plugins
        - un extrait de logs
        - un fichier suspect
        - une question générale sur la sécurité WP
        """

        prompt = f"""
Tu es un expert en cybersécurité spécialisé WordPress.
Réponds toujours en français.

Analyse la demande suivante :

{query}

Ta réponse doit contenir :
1. Les risques potentiels
2. Les vulnérabilités possibles
3. Les actions correctives recommandées
4. Les bonnes pratiques WordPress
5. Un niveau de criticité (faible / moyen / élevé)
"""

        try:
            result = subprocess.run(
                ["ollama", "run", "llama3", prompt],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace"
            )
            return result.stdout.strip() or "⚠️ Aucune réponse reçue."
        except Exception as e:
            return f"Erreur WordPressSecuritySkill : {e}"
