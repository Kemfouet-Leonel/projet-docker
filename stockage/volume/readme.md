  ### L'une des manières de faire persister les données mếme après suppression du conteneur est la creation d'un volume nommés. 
 
  ######## Pour la création d'un volume on utilise
 
   ```
    docker volume create nom_volume 
   ```

   ###### Monter un volume nommé donnees-app dans un conteneur 

   ``` 
    docker run -d \
        --name conteneur-volume \
        --mount source=donnees-app,target=/data \
        ubuntu:24.04 \
        sleep infinity
   ```

  ######## Création d'un fichier dans le volume 

  ```
   docker exec conteneur-volume bash -c \
         'echo "Mes données persistantes" > /data/information.txt'
  ```

   ###### suppression du conteneur
   
  ```
    docker rm -f conteneur
  ```
 
  ###### Création d'un autre conteneur avec le même volume 

   ```
     docker run -d \
         --name conteneur-volume-2 \
         --mount source=donnees-app,target=/data \
         ubuntu:24.04 \
         sleep infinity
    ```

  ###### Vérification de la persistance des données 

   ``` 
    docker exec conteneur-volume-2 cat /data/information.txt
   ```

   ######## Suppression du conteneur et du volume

  ```
    docker rm -f conteneur-volume-2
    docker volume rm donnees-app
  ```

   ##### Suppression de tous les volumes inutilisés

   ```
     docker volume prune
   ```
