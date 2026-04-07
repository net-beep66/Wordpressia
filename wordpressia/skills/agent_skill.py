import subprocess
import re


# ---------------------------------------------------------
# 🔥 Fonction de nettoyage des réponses IA
# ---------------------------------------------------------
def clean_output(text: str) -> str:
    if not isinstance(text, str):
        return text

    # 1) Supprimer les codes ANSI
    ansi_escape = re.compile(r'\x1B\[[0-?]*[ -/]*[@-~]')
    text = ansi_escape.sub('', text)

    # 2) Corriger les encodages cassés (Ã© → é)
    try:
        text = text.encode("latin1").decode("utf-8")
    except:
        pass

    # 3) Supprimer les caractères de contrôle invisibles
    text = re.sub(r'[\x00-\x1F\x7F]', '', text)

    return text.strip()


# ---------------------------------------------------------
# 🔥 AgentSkill (version optimisée)
# ---------------------------------------------------------
class AgentSkill:
    def __init__(self, router):
        self.router = router

    def run(self, query):
        """
        Agent autonome : analyse la demande et choisit les skills à utiliser.
        """

        p = query.lower()

        # ---------------------------------------------------------
        # 🔥 ROUTAGE DIRECT (WooCommerce, logs, SEO, perf…)
        # ---------------------------------------------------------
        if any(w in p for w in ["woocommerce", "commande", "order", "client", "panier", "achat"]):
            return self.router.route("woo", query)

        if any(w in p for w in ["log", "erreur", "attack", "intrusion"]):
            return self.router.route("logs", query)

        if "seo" in p or "référencement" in p:
            return self.router.route("seo", query)

        if "lent" in p or "performance" in p:
            return self.router.route("perf", query)

        if "sql" in p:
            return self.router.route("sql", query)

        # ---------------------------------------------------------
        # 🔥 PLANIFICATION LLM (cas complexes uniquement)
        # ---------------------------------------------------------
        planning_prompt = f"""
Tu es un agent autonome. Voici les skills disponibles :

- ai : analyse générale
- sql : analyse SQL
- wpsec : sécurité WordPress
- logs : analyse de logs
- woo : WooCommerce
- seo : SEO
- perf : performance WordPress

Analyse la demande suivante :

{query}

Réponds uniquement avec UNE SEULE skill, la plus pertinente.
Ne donne aucune explication.
"""

        try:
            plan = subprocess.run(
                ["ollama", "run", "llama3", planning_prompt],
                capture_output=True,
                text=True
            ).stdout.strip()

        except Exception as e:
            return f"Erreur AgentSkill (planification) : {e}"

        skill = plan.strip().lower()

        # ---------------------------------------------------------
        # 🔥 Exécution de la skill choisie
        # ---------------------------------------------------------
        try:
            result = self.router.route(skill, query)
        except Exception as e:
            result = f"Erreur lors de l'exécution du skill {skill} : {e}"

        # ---------------------------------------------------------
        # 🔥 Pas de fusion inutile → on renvoie directement la réponse
        # ---------------------------------------------------------
        return clean_output(str(result))
