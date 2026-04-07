import subprocess

class AISkill:
    def run(self, query):
        try:
            result = subprocess.run(
                ["ollama", "run", "llama3", query],
                capture_output=True,
                text=True,
                encoding="utf-8",      # ← Correction ici
                errors="replace"       # ← Évite les crashs
            )
            return result.stdout.strip() or "⚠️ Aucune réponse reçue."
        except Exception as e:
            return f"Erreur IA : {e}"