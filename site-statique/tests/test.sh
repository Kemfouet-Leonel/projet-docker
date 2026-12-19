#!/bin/bash
set -e

echo "Lancement du test HTTP sur http://localhost:8080"
RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:8080)

if [ "$RESPONSE" -eq 200 ]; then
  echo "✅ Succès : Le serveur répond avec le code 200."
  exit 0
else
  echo "❌ Échec : Code de réponse inattendu ($RESPONSE)."
  exit 1
fi
