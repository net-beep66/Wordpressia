import subprocess

class LogAnalyzerSkill:
    def run(self, logs):
        """
        Analyse des logs Apache/Nginx/WordPress.
        'logs' peut être :
        - une ou plusieurs lignes de logs
        - un extrait de fichier
        - un message d'erreur PHP
        - un comportement suspect
        """

        prompt = f"""
Tu es un expert en cybersécurité spécialisé dans l'analyse de logs Apache, Nginx et WordPress.
Réponds toujours en français.

Analyse les logs suivants :

{logs}

Ta réponse doit contenir :
1. Les attaques ou anomalies détectées (SQLi, XSS, brute force, scans, bots, injections)
2. Les IP suspectes et leur comportement
3. Les risques potentiels
4. Les actions correctives recommandées
5. Un niveau de criticité (faible / moyen / élevé)
6. Une explication simple pour un humain non technique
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
            return f"Erreur LogAnalyzerSkill : {e}"
