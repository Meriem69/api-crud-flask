# API CRUD — Gestion de clients (Flask)

Application web complète de gestion de clients avec authentification sécurisée et opérations CRUD, construite avec Flask et SQLite. Le projet s'appuie sur les données clients du e-commerce brésilien Olist.

## Fonctionnalités

- **Authentification** : inscription et connexion avec mots de passe hachés (Werkzeug), gestion de session
- **CRUD complet** sur les clients : création, lecture, mise à jour, suppression
- **Tableau de bord** listant les clients enregistrés
- **Base SQLite** avec requêtes paramétrées (protection contre les injections SQL)

## Stack technique

- Python 3
- Flask (routing, sessions, templates Jinja2)
- SQLite
- Werkzeug (hachage des mots de passe)
- HTML / CSS

## Routes

| Route | Méthode | Description |
|-------|---------|-------------|
| `/register` | GET / POST | Inscription d'un utilisateur |
| `/login` | GET / POST | Connexion |
| `/dashboard` | GET | Liste des clients |
| `/add` | GET / POST | Ajouter un client |
| `/update/<id>` | POST | Modifier un client |
| `/delete/<id>` | POST | Supprimer un client |

## Installation

```bash
# 1. Cloner le dépôt
git clone https://github.com/Meriem69/api-crud-flask.git
cd api-crud-flask

# 2. Créer un environnement virtuel
python -m venv venv
source venv/bin/activate      # Windows : venv\Scripts\activate

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Lancer l'application
python app.py
```

L'application est ensuite accessible sur `http://localhost:5000`.

> La base de données est créée automatiquement au premier lancement.

## Sécurité

- Mots de passe jamais stockés en clair (hachage `generate_password_hash`)
- Requêtes SQL paramétrées
- Clé secrète de session via variable d'environnement (`SECRET_KEY`)

## Structure

```
api-crud-flask/
├── app.py              # Application Flask (routes, logique CRUD, auth)
├── templates/          # Pages HTML (Jinja2)
├── static/             # CSS et images
├── requirements.txt
└── README.md
```

## Auteure

Meriem Abdelouahed — projet réalisé dans le cadre de la formation Développeur en Intelligence Artificielle (Simplon x Microsoft).
