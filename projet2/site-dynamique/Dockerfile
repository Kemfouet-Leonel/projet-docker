FROM python:3.12-slim

WORKDIR /app

# Installation des dépendances avant la copie du code pour optimiser le cache Docker
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code applicatif et création du répertoire de données persistantes
COPY . .
RUN mkdir -p /data

EXPOSE 5000

CMD ["python", "app.py"]
