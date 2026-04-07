import subprocess

class SQLSkill:
    def run(self, query):
        """
        Analyse ou génère du SQL via le modèle IA.
        Le paramètre 'query' est une instruction en langage naturel ou du SQL brut.
        """

        prompt = f"""
Tu es un expert SQL francophone. Réponds toujours en français, même si la requête est en anglais.

Analyse ou améliore la requête suivante :

{query}

Réponds toujours avec :
1. Une explication claire
2. Une version optimisée si possible
3. Les risques éventuels (sécurité, performance)
4. Une version finale recommandée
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
            return f"Erreur SQLSkill : {e}"
