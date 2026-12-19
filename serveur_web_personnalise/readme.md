 ## Construction d'un site web personnalisée 


  Contenu du site web : voir index.html 
 
 Dans le Dockerfile : 
  - Ajout des informations de personnalisation 
     * LABEL maintainer="apprenant-devops"  // information sur le responsable 
     * LABEL version="1.0"        // indication de la version 
     * LABEL description="Serveur web Nginx personnalisé" // description
 
  - COPY index.html /usr/share/nginx/html/index.html

 Construction de l'image avec la commande build

  ```
   docker build -t mon-site-web:1.0 .
  ```

 Lancement du conteneur à partir de l'image générée 

  ```
  docker run -d --name mon-site-personnalise -p 8100:80 \
  mon-site-web:1.0
  ```

  Vérification du site web construit

  ```
    curl -I http://localhost:8100
  ``` 

  Création d'un fichier .dockerignore

  ```
    .git
    .gitignore
    .env
    *.log
    *.tmp
    __pycache__
  ``` 

  Exportation de l'image dans un fichier 
 
  ```
   docker image save -o mon-site-web.tar mon-site-web:1.1
  ```

  Pour publier ton image sur DockerHub, il faut se connecter, la renommer suivant le format username_Dockerhub/nom_repository:version
 
  ```
   docker tag mon-site-web:1.0 kemfouet/mon-site-web:1.0 
   docker push kemfouet/mon-site-web:1.0 
  ```
  
   Suppression du conteneur 

  ```
   docker rm -f mon-site-web:1.0
  ```
