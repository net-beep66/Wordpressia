from wordpressia.skills.base_skill import BaseSkill
import re
from collections import Counter

class Error500Skill(BaseSkill):

    def execute(self, command: str):
        command = command.lower()

        if "500" in command or "erreur" in command or "log" in command:
            return self.analyze_log_file()

        return "Je peux analyser les erreurs 500 si tu me fournis un fichier log."

    def analyze_log_file(self, log_path="error.log"):
        try:
            with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
        except FileNotFoundError:
            return "Aucun fichier error.log trouvé dans src/. Place ton fichier log ici."

        fastcgi = self.detect_fastcgi(content)
        script_output = self.detect_script_output(content)
        php_errors = self.detect_php_errors(content)
        plugins = self.detect_plugins(content)
        ovh_patterns = self.detect_ovh_patterns(content)

        plugin_probabilities = self.compute_plugin_probabilities(plugins, php_errors, fastcgi, script_output)

        analysis = self.generate_ai_analysis(
            fastcgi, script_output, php_errors, plugins, ovh_patterns, plugin_probabilities
        )

        return {
            "fastcgi_errors": fastcgi,
            "script_output_errors": script_output,
            "php_errors": php_errors,
            "plugins_detectes": plugins,
            "patterns_ovh": ovh_patterns,
            "probabilites_plugins": plugin_probabilities,
            "analyse_ia": analysis
        }

    # --- Détection des erreurs ---

    def detect_fastcgi(self, content):
        return re.findall(r"(AH101[0-9]+:.*)", content)

    def detect_script_output(self, content):
        return re.findall(r"(End of script output before headers:.*)", content)

    def detect_php_errors(self, content):
        return re.findall(r"(PHP (Fatal|Warning|Notice).*?)\n", content)

    def detect_plugins(self, content):
        plugins = re.findall(r"/wp-content/plugins/([^/]+)/", content)
        return list(set(plugins))

    def detect_ovh_patterns(self, content):
        patterns = {
            "timeout": r"Timeout|timed out|504",
            "memory": r"Allowed memory size|Out of memory",
            "cpu": r"resource temporarily unavailable|CPU",
            "fcgi": r"FastCGI|AH101",
        }

        detected = {}

        for key, pattern in patterns.items():
            matches = re.findall(pattern, content, re.IGNORECASE)
            if matches:
                detected[key] = len(matches)

        return detected

    # --- Probabilités plugins ---

    def compute_plugin_probabilities(self, plugins, php_errors, fastcgi, script_output):
        scores = Counter()

        # Si un plugin apparaît dans les logs → score élevé
        for p in plugins:
            scores[p] += 5

        # Si erreurs PHP → plugin lié au fichier
        for err in php_errors:
            match = re.search(r"/wp-content/plugins/([^/]+)/", err[0])
            if match:
                scores[match.group(1)] += 10

        # FastCGI / script output → souvent plugins lourds
        if fastcgi or script_output:
            for p in plugins:
                scores[p] += 3

        # Normalisation en pourcentage
        total = sum(scores.values())
        if total == 0:
            return {}

        return {plugin: round((score / total) * 100, 2) for plugin, score in scores.items()}

    # --- Analyse IA automatique ---

    def generate_ai_analysis(self, fastcgi, script_output, php_errors, plugins, ovh_patterns, plugin_probabilities):
        causes = []
        solutions = []

        # FastCGI OVH
        if fastcgi:
            causes.append("Le serveur PHP a interrompu l'exécution avant d'envoyer une réponse (FastCGI OVH).")
            solutions.append("Augmenter la mémoire PHP, réduire les plugins lourds, vérifier les scripts qui consomment trop.")

        # Script output
        if script_output:
            causes.append("Un script PHP s'arrête avant d'envoyer les headers HTTP (erreur 500 silencieuse).")
            solutions.append("Souvent causé par un plugin ou thème qui plante.")

        # Patterns OVH
        if ovh_patterns:
            causes.append(f"Patterns OVH détectés : {ovh_patterns}")
            if "timeout" in ovh_patterns:
                solutions.append("Augmenter max_execution_time et vérifier les plugins lents.")
            if "memory" in ovh_patterns:
                solutions.append("Augmenter memory_limit dans .ovhconfig.")
            if "cpu" in ovh_patterns:
                solutions.append("Réduire les plugins gourmands en CPU.")

        # Plugins suspects
        if plugin_probabilities:
            top = max(plugin_probabilities, key=plugin_probabilities.get)
            causes.append(f"Plugin le plus probable : {top} ({plugin_probabilities[top]}%).")
            solutions.append(f"Désactive temporairement le plugin {top} pour confirmer.")

        if not (fastcgi or script_output or php_errors):
            return "Aucune erreur détectée dans le log."

        return {
            "cause_probable": causes,
            "actions_recommandees": solutions
        }
