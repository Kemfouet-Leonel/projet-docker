# 🚀 Projet 1 - Création d'un Site Statique avec Nginx et Docker

Ce projet consiste à déployer un site web statique léger et performant à l'aide d'un serveur web **Nginx** conteneurisé avec **Docker**. Il s'inscrit dans une démarche DevOps intégrant le versionnement Git, la reproductibilité des environnements et l'automatisation des tests.

---

## 📋 Table des matières

1. [Architecture du projet](#-architecture-du-projet)
2. [Prérequis](#-prérequis)
3. [Installation et Configuration](#-installation-et-configuration)
4. [Lancement reproductible](#-lancement-reproductible)
5. [Tests et Validation](#-tests-et-validation)
6. [Gestion Git et Bonnes Pratiques](#-gestion-git-et-bonnes-pratiques)
7. [Nettoyage](#-nettoyage)

---

## 📁 Architecture du projet

Voici la structure recommandée pour ce dépôt GitHub :

```text
site-statique/
├── html/
│   └── index.html          # Page d'accueil du site statique
├── tests/
│   └── test.sh             # Script de test automatisé (optionnel)
├── .dockerignore           # Fichiers à exclure du build Docker
├── .gitignore              # Fichiers à exclure du suivi Git
├── docker-compose.yml      # Orchestration simplifiée du conteneur
├── Dockerfile              # Recette de construction de l'image Docker
└── README.md               # Documentation du projet
```

---

## ⚙️ Installation et Configuration

### 1. Initialisation de l'espace de travail

Créez le répertoire du projet et le fichier HTML de base :

```bash
mkdir site-statique && cd site-statique
mkdir -p html
echo ' <h1> Portfolio Docker </h1> 
<h1> Projet 1 : Creation d'un site statique </h1> ' > html/index.html
```

### 2. Création du `Dockerfile`

Le projet utilise l'image officielle `nginx:alpine` pour garantir une empreinte mémoire minimale et une sécurité accrue.

```dockerfile
FROM nginx:alpine

# Copie des fichiers statiques dans le répertoire par défaut de Nginx
COPY html/ /usr/share/nginx/html/

# Exposition du port HTTP standard
EXPOSE 80
```

### 3. Configuration de `docker-compose.yml`

Pour faciliter un lancement reproductible sans avoir à retenir les options de la ligne de commande, créez un fichier `docker-compose.yml` à la racine :

```yaml
services:        
  web:
    container_name: site-statique-nginx 
    # construction de l'image à partir du Dockerfile situé dans le répertoire courant
    build:
      context: .
      dockerfile: Dockerfile
    image: site-statique:1.0
    container_name: site-statique-nginx
    ports:
      - "8080:80"     # mapping des ports
    volumes:
      - html:/usr/share/nginx/html:ro  
    restart: unless-stopped    # Redémarre automatiquement le conteneur s'il plante
```

---

## 🚀 Lancement reproductible

Vous avez deux méthodes pour construire et démarrer l'application.

### Méthode A : Via Docker CLI (Standard)

1. **Construire l'image Docker :**
   ```bash
   docker build -t site-statique:1.0 .
   ```

2. **Lancer le conteneur en arrière-plan (`-d`) :**
   ```bash
   docker run -d --name site -p 8080:80 site-statique:1.0
   ```

### Méthode B : Via Docker Compose 

Une seule commande permet de construire l'image et de démarrer le service :

```bash
docker compose up -d --build
```

---

## 🧪 Tests et Validation

Une fois le conteneur démarré, vérifiez son bon fonctionnement à l'aide des étapes suivantes :

### 1. Vérification de l'état du conteneur
Assurez-vous que le conteneur est bien en cours d'exécution (`Up`) :
```bash
docker ps 
```

### 2. Test fonctionnel HTTP
Interrogez le serveur web local sur le port `8080` :
```bash
curl -i http://localhost:8080
```

**Résultat attendu :**
* **Code de statut HTTP :** `200 OK`
* **Corps de la réponse :** `<h1>Portfolio Docker</h1>`
  `<h1> Projet 1 : Creation d'un site statique </h1>`



---

## 📦 Gestion Git et Bonnes Pratiques

Pour sauvegarder proprement ce projet sur votre dépôt GitHub :

1. **Initialiser le dépôt local :**
   ```bash
   git init
   ```

2. **Créer un fichier `.gitignore` et `.dockerignore` :**
   ```bash
   echo -e ".DS_Store \n*.log" > .gitignore
   echo -e ".git \n .gitignore \n README.md \n docker-compose.yml" > .dockerignore
   ```

3. **Effectuer le premier commit et pousser :**
   ```bash
   git add .
   git commit -m "feat: initialisation du site statique Nginx avec Docker"
   git push
   ```

