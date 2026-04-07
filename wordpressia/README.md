# orchestrator

🧠 Orchestrateur IA – Automatisation WordPress, WooCommerce & Analyse Système

Cet orchestrateur est un agent modulaire capable d’exécuter des tâches complexes grâce à un système de skills spécialisés.
Il s’appuie sur un LLM local (Ollama), des services internes (MySQL, WordPress API, WooCommerce API), et un routeur intelligent permettant de sélectionner automatiquement le skill adapté à la requête.
🚀 Fonctionnalités principales
🔧 Skills disponibles

L’orchestrateur inclut plusieurs compétences spécialisées :

    HelloSkill – Skill de test simple

    AISkill – Interaction directe avec le LLM

    SQLSkill – Exécution de requêtes MySQL

    WooCommerceSkill – Gestion produits, commandes, catégories

    SEOSkill – Analyse SEO, génération de contenus optimisés

    PerformanceSkill – Analyse de performance WordPress

    WordPressSecuritySkill – Audit de sécurité WordPress

    WordPressAPISkill – Interaction générique avec l’API WP

    Error500Skill – Analyse automatique des erreurs 500

    GutenbergSkill – Génération de pages Gutenberg via LLM

    LogAnalyzerSkill – Analyse de logs serveur

    AgentSkill – Agent autonome utilisant les autres skills

Chaque skill est isolé, testable, et facilement extensible.
🏗️ Architecture du projet
Code

orchestrator/
│
├── src/
│   ├── main.py                 # Point d’entrée
│   ├── router/                 # Router intelligent
│   │   └── router.py
│   ├── skills/                 # Tous les skills
│   │   ├── gutenberg_skill.py
│   │   ├── error500_skill.py
│   │   ├── woocommerce_skill.py
│   │   ├── seo_skill.py
│   │   ├── performance_skill.py
│   │   ├── wp_security.py
│   │   ├── ai_skill.py
│   │   ├── sql_skill.py
│   │   └── ...
│   ├── services/               # Services externes
│   │   ├── wordpress_api.py
│   │   ├── mysql_client.py
│   │   ├── wc_api.py
│   │   └── ...
│   ├── utils/                  # Fonctions utilitaires
│   ├── models/                 # Modèles internes
│   └── llm_client.py           # Client Ollama
│
├── requirements.txt
├── README.md
└── .gitignore

⚙️ Installation
1. Cloner le projet
bash

git clone https://github.com/<ton-user>/orchestrator.git
cd orchestrator

2. Créer un environnement virtuel
bash

python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows

3. Installer les dépendances
bash

pip install -r requirements.txt

4. Installer Ollama + modèles

Télécharger Ollama :
https://ollama.com/download

Installer un modèle (exemple : Mistral) :
bash

ollama pull mistral

▶️ Utilisation

Lancer l’orchestrateur :
bash

python src/main.py

Exemples de commandes :
Code

ai: explique-moi la différence entre HTTP et HTTPS
sql: SELECT * FROM wp_users LIMIT 5
woo: crée un produit "ESC 45A" à 49.90€
gutenberg: génère une page produit pour un ESC 45A
wpsec: analyse la sécurité du site
error500: analyse le fichier error.log

Le router détecte automatiquement le skill adapté.
🧩 Ajouter un nouveau Skill

Créer un fichier dans src/skills/ :
python

from skills.base_skill import BaseSkill

class MonSkill(BaseSkill):
    def execute(self, command, context=None):
        return {"message": "Skill exécuté", "input": command}

Puis l’enregistrer dans main.py :
python

router.register_skill("monskill", MonSkill)

🧪 Tests

Les tests unitaires sont dans src/ :

    test_error500.py

    test_mysql.py

    test_skill_woo.py

    test_wcapi.py

Lancer les tests :
bash

pytest

🔐 Configuration WordPress / WooCommerce

Créer un utilisateur WordPress avec un mot de passe d’application :
Code

WP Admin → Utilisateurs → Profil → Mots de passe d’application

Configurer les accès dans les services :

    services/wordpress_api.py

    services/wc_api.py

    services/mysql_client.py

🛠️ Roadmap

    [ ] Ajout d’un système de logs centralisé

    [ ] Ajout d’un agent autonome avancé

    [ ] Intégration Redis pour le caching

    [ ] Interface web (FastAPI + React)

    [ ] Génération automatique de templates Gutenberg avancés

📄 Licence

Projet privé – utilisation interne uniquement.