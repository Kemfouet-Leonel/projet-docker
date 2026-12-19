# Flask Production - Docker Multi-stage Build

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)   ![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)   ![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)

## 1. Présentation

Ce projet consiste à conteneuriser une application web Python avec Flask en appliquant les bonnes pratiques Docker : optimisation des images, configuration par variables d'environnement, sécurité et surveillance de l'état du conteneur.

## 2. Objectifs

- Développer une application web avec Flask et gérer ses dépendances Python.
- Créer un Dockerfile multi-stage afin de séparer la construction de l'environnement d'exécution.
- Utiliser `ARG` pour paramétrer la construction et `ENV` pour configurer l'application.
- Configurer `CMD` pour démarrer automatiquement l'application.
- Exécuter l'application avec un utilisateur non privilégié.
- Configurer un `HEALTHCHECK` pour vérifier la disponibilité de l'application.
- Construire, versionner, tester et préparer la publication d'une image Docker.


## 3. Structure proposée du projet

```text
flask-production/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

## 4. Construction de l'image Docker

Depuis le répertoire contenant le Dockerfile :

```bash
docker build --build-arg APP_VERSION=2.0 -t flask-production:2.0 .
```

| Option | Signification |
| --- | --- |
| `--build-arg APP_VERSION=2.0` | Transmet la version à un argument déclaré dans le Dockerfile |
| `-t flask-production:2.0` | Attribue un nom et un tag à l'image |
| `.` | Définit le contexte de construction |


## 5. Démarrage du conteneur

```bash
docker run -d \
  --name flask-production \
  -p 5000:5000 \
  -e APP_ENV=production \
  -e APP_NAME="Portfolio DevOps" \
  flask-production:2.0
```

| Option | Signification |
| --- | --- |
| `-d` | Exécute le conteneur en arrière-plan |
| `--name` | Attribue un nom au conteneur |
| `-p 5000:5000` | Publie le port 5000 du conteneur sur le port 5000 de la machine |
| `-e` | Définit une variable d'environnement |

## 6. Tests et vérifications

##### 6.1. Vérifier le conteneur

```bash
docker ps --filter name=flask-production
```

##### 6.2. Tester la page d'accueil

```bash
curl -i http://localhost:5000/
```

Résultat attendu : une réponse HTTP `200 OK`.

### 6.3. Examiner les logs

```bash
docker logs flask-production
docker logs -f flask-production
```

Utiliser `Ctrl+C` pour quitter le suivi des logs sans arrêter le conteneur.

### 6.4. Vérifier le HEALTHCHECK

```bash
docker inspect --format='{{.State.Health.Status}}' flask-production
```

Résultat attendu : `healthy` après réussite des vérifications configurées dans le Dockerfile. Les autres états possibles sont `starting` et `unhealthy`.

### 6.5. Vérifier l'utilisateur non privilégié

```bash
docker exec flask-production id
docker exec flask-production whoami
```

Résultat attendu : un utilisateur dont l'UID est différent de zéro.

### 6.6. Vérifier les variables d'environnement

```bash
docker exec flask-production printenv APP_ENV APP_NAME
```

Résultat attendu :

```text
production
Portfolio DevOps
```

## 7. Fiche mémo - Instructions Dockerfile

| Instruction | Rôle |
| --- | --- |
| `FROM` | Définit une image de base ou une nouvelle étape de construction |
| `WORKDIR` | Définit le répertoire de travail |
| `COPY` | Copie des fichiers dans l'image |
| `RUN` | Exécute une commande pendant la construction |
| `ARG` | Définit un argument de construction |
| `ENV` | Définit une variable d'environnement persistante dans l'image |
| `USER` | Définit l'utilisateur utilisé pour les instructions suivantes et l'exécution par défaut |
| `EXPOSE` | Documente le port utilisé par l'application |
| `HEALTHCHECK` | Configure une vérification périodique de l'état du conteneur |
| `CMD` | Définit la commande de démarrage par défaut |

### Architecture multi-stage

```mermaid
flowchart LR
    A[Code Python et dépendances] --> B[Stage 1 : Build]
    B --> C[Stage 2 : Runtime]
    C --> D[Image Flask]
    D --> E[Conteneur non-root]
    E --> F[Tests HTTP et HEALTHCHECK]
```

Le principe consiste à ne transférer vers l'image finale que les éléments nécessaires à l'exécution. Un fichier `.dockerignore` permet également d'exclure les fichiers inutiles du contexte de construction.

## 8. Publication sur Docker Hub

Créer un dépôt `flask-production` sur Docker Hub, puis remplacer `VOTRE_IDENTIFIANT` par son identifiant Docker Hub.

```bash
docker login
docker tag flask-production:2.0 VOTRE_IDENTIFIANT/flask-production:2.0
docker push VOTRE_IDENTIFIANT/flask-production:2.0
```

Pour télécharger l'image publiée :

```bash
docker pull VOTRE_IDENTIFIANT/flask-production:2.0
```

## 9. Nettoyage

Arrêter et supprimer le conteneur :

```bash
docker stop flask-production
docker rm flask-production
```

Alternative en une seule commande :

```bash
docker rm -f flask-production
```

Supprimer éventuellement l'image locale :

```bash
docker image rm flask-production:2.0
```

## 10. Bonnes pratiques et perspectives

- Utiliser une image de base légère et des dépendances versionnées.
- Ne pas intégrer de secrets dans les instructions `ARG` ou `ENV` du Dockerfile.
- Utiliser un serveur WSGI tel que Gunicorn pour un véritable déploiement en production, plutôt que le serveur de développement Flask.
- Automatiser les tests et la publication avec GitHub Actions.
- Analyser les vulnérabilités de l'image avant publication.

