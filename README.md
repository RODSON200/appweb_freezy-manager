# 🍹 Freezy Manager

Freezy Manager est une application web de gestion de produits et de ventes développée avec **Django**.  
Elle permet de gérer un petit business que j'ai actuellement (vente de jus) avec authentification des utilisateurs et contrôle des opérations CRUD.



## 🚀 Fonctionnalités

### 📦 Gestion des produits
- Ajouter un produit
- Modifier un produit
- Supprimer un produit
- Afficher la liste des produits
- Voir les détails des produits

### 💰 Gestion des ventes
- Ajouter une vente
- Lier une vente à un produit
- Lier une vente à un utilisateur
- Afficher l’historique des ventes
- Mise à jour automatique du stock

### 🔐 Authentification
- Inscription utilisateur
- Connexion / Déconnexion
- Protection des pages sensibles (CRUD)
- Accès public limité à la lecture des produits

### 🎨 Interface utilisateur
- Interface moderne avec Bootstrap
- Design responsive
- Navbar dynamique (login/logout)
- Footer informatif


## 🧱 Technologies utilisées

- Python 3.14.3
- Django 4.1
- SQLite (base de données)
- HTML5 / CSS3
- Bootstrap 5
- JavaScript (interactions simples)
- Django Widget Tweaks
- Summernote (éditeur riche)



## 📁 Architecture du projet
freezy_manager/
│
├── gestion/ # Application principale
│ ├── models.py # Produits, Ventes
│ ├── views.py # Logique métier
│ ├── forms.py # Formulaires Django
│ ├── urls.py # Routes de l'app
│
├── templates/ # Templates HTML
│ ├── base.html # Layout principal
│ ├── produits/
│ ├── ventes/
│ ├── registration/
│
├── static/ # Fichiers statiques
│ ├── css/
│ ├── js/
│ 
│
├── db.sqlite3 # Base de données
├── manage.py
└── README.md


---

## ⚙️ Installation du projet

### 1️⃣ Cloner le projet
```bash
git clone https://github.com/ton-utilisateur/freezy-manager.git
cd freezy-manager

2️⃣ Créer un environnement virtuel
python virtualenv env

Activer :source env/Scripts/activate

3️⃣ Installer les dépendances
pip install django
pip install django-widget-tweaks
pip install django-summernote

4️⃣ Appliquer les migrations
python manage.py makemigrations
python manage.py migrate

5️⃣ Créer un super utilisateur
python manage.py createsuperuser

6️⃣ Lancer le serveur
python manage.py runserver
7️⃣ Accéder à l’application
http://127.0.0.1:8000/
🔐 Accès admin
http://127.0.0.1:8000/admin/
🎯 Règles du projet
🔓 Lecture des produits accessible à tous
🔒 Création / modification / suppression = utilisateurs connectés seulement
📉 Stock automatiquement mis à jour après une vente


👨‍💻 Auteur

Développé par : Rodson Bernadin
Projet académique — Gestion de stock et ventes(jus)

⭐ Améliorations futures
Graphiques (Chart.js)
API REST avec Django REST Framework
