 
  ######  Un bind mount permet de partager directement un fichier ou un répertoire de ton ordinateur avec un conteneur.
 
   1- creation d'un fichier index.html
   2- Démarrage nginx en utilisant le fichier index.html crée ci-desssus 

      ```
        docker run -d \
            --name nginx-bind \
            -p 8092:80 \
            --mount type=bind,source="Documents/Github/projet-docker/stockage/bind-mounts",target=/usr/share/nginx/html \
            nginx:stable
      ```

   3- Vérificaion 
   
     ```
       curl http://localhost:8092
     ```

   4- Modification du fichier index.html 
   5- Remontage du fichier index.html dans nginx en utilisant l'option -v au lieu de --mount

     ``` 
        docker run -d \
            --name nginx-v \
            -p 8092:80 \
            -v index.html:/usr/share/nginx/html \
            nginx:stable
     ``` 
