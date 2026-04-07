from skills.error500_skill import Error500Skill

skill = Error500Skill()

result = skill.execute("analyse erreur 500")

print("\n=== FASTCGI ===")
print(result["fastcgi_errors"])

print("\n=== SCRIPT OUTPUT ===")
print(result["script_output_errors"])

print("\n=== PHP ERRORS ===")
print(result["php_errors"])

print("\n=== PLUGINS DETECTES ===")
print(result["plugins_detectes"])

print("\n=== PATTERNS OVH ===")
print(result["patterns_ovh"])

print("\n=== PROBABILITES PLUGINS ===")
print(result["probabilites_plugins"])

print("\n=== ANALYSE IA ===")
print(result["analyse_ia"])
