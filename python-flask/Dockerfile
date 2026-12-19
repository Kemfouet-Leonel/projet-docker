# ==========================================
# ETAPE 1 : CONSTRUCTION DES DEPENDANCES
# ==========================================

FROM python:3.12-slim AS builder

WORKDIR /build

# Eviter les fichiers .pyc et les sorties Python tamponnées
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Copier les dépendances
COPY requirements.txt .

# Installer les dépendances dans un répertoire séparé
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt


# ==========================================
# ETAPE 2 : IMAGE DE PRODUCTION
# ==========================================

FROM python:3.12-slim AS production

# Métadonnées
LABEL project="docker-flask-production"
LABEL maintainer="devops-portfolio"

# Arguments de construction
ARG APP_VERSION=1.0

# Variables d'environnement
ENV APP_NAME="Docker Flask Application"
ENV APP_ENV=production
ENV APP_VERSION=${APP_VERSION}
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Récupérer les dépendances de l'étape builder
COPY --from=builder /install /usr/local

# Copier le code source
COPY app.py .

# Port applicatif
EXPOSE 5000

# Vérification de santé
HEALTHCHECK --interval=30s \
            --timeout=5s \
            --start-period=10s \
            --retries=3 \
            CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/health', timeout=3)" || exit 1

# Commande de démarrage
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]
