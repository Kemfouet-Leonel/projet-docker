  ## Décription du projet

 Nous voulons déployer deux sites Web :
   - Site 1 : présente une entreprise informatique.
   - Site 2 : présente son service de formation.
 Les deux sites seront construits à partir de Dockerfiles, connectés au même réseau et accessibles depuis Ubuntu.

 Nous utiliserons :
   - services
   - build
   - ports
   - volumes
   - networks
   - environment
   - .env


 #### Construire les images
  
  ```
   docker compose build 
  ```

 #### Démarrer les conteneurs 

  ```
   docker compose up -d
  ```
 
 #### Tester le reseau Docker 
 
 ```
  docker compose exec serveur1 sh
  wget -qO- http://serveur2
  exit
 ```
