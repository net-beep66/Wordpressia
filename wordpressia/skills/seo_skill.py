import subprocess

class SEOSkill:
    def run(self, query):
        """
        Analyse SEO d'un texte, d'une page, d'un produit ou d'un contenu.
        'query' peut être :
        - un texte à optimiser
        - une fiche produit
        - un article de blog
        - une page WordPress
        - une liste de mots-clés
        """

        prompt = f"""
Tu es un expert SEO senior spécialisé WordPress et WooCommerce.
Réponds toujours en français.

Analyse le contenu suivant :

{query}

Ta réponse doit contenir :
1. Analyse SEO générale (structure, lisibilité, intention)
2. Problèmes détectés (Hn, mots-clés, duplication, longueur)
3. Recommandations d'amélioration
4. Liste de mots-clés pertinents
5. Proposition d'un Title optimisé
6. Proposition d'une Meta Description optimisée
7. Suggestions pour améliorer le référencement naturel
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
            return f"Erreur SEOSkill : {e}"
