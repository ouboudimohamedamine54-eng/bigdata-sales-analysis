PROJET BIG DATA : ANALYSE DES VENTES D'UN MAGASIN

1. PRESENTATION
Ce projet consiste a analyser les ventes d'un magasin en utilisant
Hadoop et le modele de programmation MapReduce.

2. TECHNOLOGIES UTILISEES
- Hadoop HDFS
- Hadoop MapReduce
- Python
- HTML
- CSS
- JavaScript
- Chart.js
- HTTP Server Python

3. DONNEES
Le fichier ventes.csv contient les donnees des ventes du magasin.

4. ANALYSES REALISEES
- Chiffre d'affaires et quantite par produit.
- Chiffre d'affaires par categorie.
- Chiffre d'affaires par date.
- Quantite vendue par categorie.
- Classement des produits selon les quantites vendues.

5. RESULTATS PRINCIPAUX
- Chiffre d'affaires total : 83 090 DH.
- Nombre de ventes : 15.
- Quantite totale vendue : 97.
- Produit le plus vendu : Souris (57 unites).

6. STRUCTURE
- index.html : interface web.
- static/ : fichiers CSS et JavaScript.
- server.py : serveur web et API.
- ventes.csv : donnees source.
- mapper_*.py : fonctions Mapper.
- reducer_*.py : fonctions Reducer.
- results/ : resultats des traitements MapReduce.

7. LANCEMENT DU SITE
Depuis le dossier /root/bigdata-sales :
python3 server.py

Ouvrir ensuite :
http://localhost:10002

Remarque : Hadoop doit etre demarre pour executer a nouveau
les traitements MapReduce.
