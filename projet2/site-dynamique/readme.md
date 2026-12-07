# 🌐 Projet 2 - Site Dynamique Dockerisé 

Ce projet consiste à concevoir, conteneuriser et déployer une **application web dynamique complète** reposant sur **Python (Flask)** et une base de données légère **SQLite**. 

Contrairement à un site statique, cette application permet aux utilisateurs de soumettre des données via un formulaire HTML et de les afficher dynamiquement. Le projet met l'accent sur la **persistance des données grâce aux volumes Docker**, la configuration par variables d'environnement et l'automatisation des tests.

---

## 🎯 Objectifs et Attendus du Projet

Dans le cadre d'un workflow DevOps reproductible, ce dépôt répond aux exigences suivantes :

1. **Application Web Dynamique :**
   * Interface web interactive (`templates/index.html`) permettant d'ajouter et de consulter des messages en temps réel.
   * Persistance des données dans une base relationnelle **SQLite**.

2. **Conteneurisation & Optimisation (`Dockerfile`) :**
   * Utilisation d'une image officielle allégée (`python:3.12-slim`).
   * Optimisation des couches de build en installant les dépendances (`requirements.txt`) avant la copie du code applicatif.
3. **Persistance des Données (`Volume Docker`) :**
   * Utilisation d'un volume nommé (`sqlite_data`) monté sur `/data` afin de garantir que les messages enregistrés survivent aux redémarrages et aux suppressions du conteneur.
4. **Orchestration & Reproductibilité (`docker-compose.yml`) :**
   * Démarrage en une seule commande incluant variables d'environnement (`APP_ENV`, `DB_PATH`), montage du volume.
5. **Qualité & Automatisation (`tests/test.sh`) :**
   * Script automatisé, l'insertion d'un message en base (`POST`), l'affichage (`GET`) et la **persistance réelle après redémarrage du conteneur**.

---

## 📁 Architecture du Projet

```text
site-dynamique/
├── app.py                 # Code source de l'application Flask et logique SQLite
├── requirements.txt       # Dépendances Python épinglées
├── templates/
│   └── index.html         # Template HTML dynamique 
├── tests/
│   └── test.sh            # Script de test automatisé (fonctionnel + persistance)
├── .dockerignore          # Fichiers exclus du contexte de build Docker
├── .gitignore             # Fichiers exclus du suivi Git (bases locales, cache Python)
├── docker-compose.yml     # Orchestration complète, volume 
├── Dockerfile             # Recette de construction de l'image Docker
└── README.md              # Documentation complète du projet
```

---

## ⚙️ Installation et Configuration

### 1. Création de l'arborescence

```bash
mkdir -p site-dynamique/templates site-dynamique/tests
cd site-dynamique
```

### 2. Dépendances Python (`requirements.txt`)

```text
flask==3.0.3
```

### 5. Recette Docker (`Dockerfile`)

```dockerfile
FROM python:3.12-slim

# Répertoire de travail dans le conteneur
WORKDIR /app

# Installation des dépendances avant la copie du code pour optimiser le cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code source et création du point de montage des données
COPY . .
RUN mkdir -p /data

# Exposition du port de l'application Flask
EXPOSE 5000

# Démarrage du serveur
CMD ["python", "app.py"]
```

### 6. Orchestration et Persistance (`docker-compose.yml`)

```yaml
services:
  web:
    build:
      context: .
      dockerfile: Dockerfile
    image: site-dynamique-flask:1.0
    container_name: site-dynamique-flask
    ports:
      - "5000:5000"
    environment:
      - APP_ENV=production
      - DB_PATH=/data/messages.db
    # Volume nommé pour persister la base SQLite hors du cycle de vie du conteneur
    volumes:
      - sqlite_data:/data
    # Surveillance périodique de l'état de santé du service
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')"]
      interval: 15s
      timeout: 5s
      retries: 3
      start_period: 5s
    restart: unless-stopped

volumes:
  sqlite_data:
```

---

## 🚀 Lancement Reproductible

### Méthode A : Via Docker Compose

Cette commande construit l'image, crée le volume persistant `sqlite_data`, injecte les variables d'environnement et démarre l'application en arrière-plan :

```bash
docker compose up -d --build
```

Accédez ensuite à l'application depuis votre navigateur à l'adresse : **http://localhost:5000**

### Méthode B : Via Docker CLI

```bash
# 1. Créer le volume persistant
docker volume create sqlite_data

# 2. Construire l'image
docker build -t site-dynamique-flask:1.0 .

# 3. Lancer le conteneur avec montage du volume
docker run -d \
  --name site-dynamique \
  -p 5000:5000 \
  -e APP_ENV=production \
  -e DB_PATH=/data/messages.db \
  -v sqlite_data:/data \
  site-dynamique-flask:1.0
```

---

## 🧪 Tests et Validation

### 1. Vérifications manuelles rapides

* **Vérifier l'état du conteneur:**
  ```bash
  docker compose ps
  ```


* **Tester :**
  ```bash
  curl -I http://localhost:5000
  ```

* **Inspecter le volume Docker créé :**
  ```bash
  docker volume inspect site-dynamique_sqlite_data
  ```

### 2. Script de test automatisé (`tests/test.sh`)

Ce script valide le démarrage, le healthcheck, l'enregistrement d'un nouveau message via formulaire (`POST`) ainsi que la **persistance des données après redémarrage du conteneur**.

```bash
#!/bin/bash
set -e

URL="http://localhost:5000"
TEST_AUTHOR="TestBot"
TEST_MSG="Message persistant $(date +%s)"

echo "1. Démarrage de la stack via Docker Compose..."
docker compose up -d --build

echo "2. Attente de la disponibilité du service (/health)..."
for i in {1..15}; do
  if curl -fsS "$URL/health" >/dev/null 2>&1; then
    break
  fi
  sleep 1
done

echo "3. Vérification du endpoint /health..."
curl -fsS "$URL/health" | grep -q '"status":"ok"'

echo "4. Soumission d'un message dynamique (POST)..."
curl -fsS -L -X POST "$URL/" \
  -d "author=$TEST_AUTHOR" \
  -d "content=$TEST_MSG" | grep -q "$TEST_MSG"

echo "5. Redémarrage du conteneur pour valider la persistance du volume..."
docker compose restart web
sleep 2

curl -fsS "$URL/" | grep -q "$TEST_MSG"

echo "✅ Succès : Le site dynamique, le healthcheck et la persistance du volume fonctionnent."
```

Rendez le script exécutable puis lancez-le :

```bash
chmod +x tests/test.sh
./tests/test.sh
```


---

## 🧹 Nettoyage et Gestion du Cycle de Vie

* **Arrêter les conteneurs tout en conservant les données enregistrées (le volume reste intact) :**
  ```bash
  docker compose down
  ```

* **Arrêter les conteneurs et supprimer le volume de données :**
  ```bash
  docker compose down -v
  ```