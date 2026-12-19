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

echo "3. Test du healthcheck..."
curl -fsS "$URL/health" | grep -q '"status":"ok"'

echo "4. Envoi d'un message dynamique (POST)..."
curl -fsS -L -X POST "$URL/" \
  -d "author=$TEST_AUTHOR" \
  -d "content=$TEST_MSG" | grep -q "$TEST_MSG"

echo "5. Redémarrage du conteneur pour vérifier la persistance du volume..."
docker compose restart web
sleep 2

curl -fsS "$URL/" | grep -q "$TEST_MSG"

echo "✅ Succès : Le site dynamique et la persistance du volume fonctionnent."
