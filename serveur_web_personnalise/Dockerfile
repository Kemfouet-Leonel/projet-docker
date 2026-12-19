# Image de base
FROM nginx:stable-alpine

# Métadonnées de l'image
LABEL maintainer="apprenant-devops"
LABEL version="1.0"
LABEL description="Serveur web Nginx personnalisé"

# Copier notre page HTML
COPY index.html /usr/share/nginx/html/index.html

# Port utilisé par Nginx
EXPOSE 80

# Commande de démarrage
CMD ["nginx", "-g", "daemon off;"]
