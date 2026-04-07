import subprocess

class PerformanceSkill:
    def run(self, query):
        """
        Analyse de performance WordPress / Core Web Vitals.
        'query' peut être :
        - une URL
        - un rapport Lighthouse
        - une description de lenteur
        - une liste de plugins
        - un problème de performance
        """

        prompt = f"""
Tu es un expert en performance WordPress et Core Web Vitals.
Réponds toujours en français.

Analyse la situation suivante :

{query}

Ta réponse doit contenir :
1. Analyse des problèmes de performance potentiels
2. Impact sur les Core Web Vitals (LCP, FID, CLS, INP)
3. Problèmes liés aux plugins, thèmes, scripts, images, base de données
4. Recommandations techniques précises
5. Optimisations rapides (quick wins)
6. Optimisations avancées (cache, CDN, compression, lazyload)
7. Priorité des actions (faible / moyen / élevé)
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
            return f"Erreur PerformanceSkill : {e}"
