# **Phase 2** : Manipulation des tests unitaites
#### Emeline Van Geel, Safwène Aribi & Ilyes Boumeshad

#
## **Introduction**

#### Le but de cette phase 2 était de pouvoir ajouter à notre site web deux pages sur lesquelles nous pouvions voir la distance entre deux aéroports donnés ainsi que les émissions engendrées par les voyages. Pour celà nous devions également testé toutes nos fonctions de calcul avec des tests unitaires et vérifier ceux-ci grâce à un système de coverage.

## **Fonctions distance et émission**
### **Fonction distance**
#### Notre fonction distance calcule, comme demandé, la distance que parcourent les avions d'un aéroport à un autre. Pour celà, elle prend en argument les coordonnées de l'aéroport de départ et de celui d'arrivée.

### **Fonction émission**
#### Cette fonction utilise la distance entre 2 aéroports, calculée grâce à la fonction présentée ci-dessus, et calcule l'empreinte carbone (en tonnes de CO2) des trajets des avions en fonction du type de moteur présents dans ces avions.

## **Tests unitaires**
### **Test distance et émission**
#### La fonction test_distance utilise 2 aéroports de base connu afin de vérifier si le résultat obtenu par la fonction distance est plus ou moins similaire à la véritable distance entre ceux-ci (nous avons donc placé un seuil d'erreur de 10%).

#### La fonction test_emission vérifie, elle, que la foncion emission fonctionne également avec une marge d'erreur de 10%.

### **Coverage**
#A faire

## **Pages de notre site**
### **Page d'accueil** ##
Notre page d'accueil est composée d'un menu déroulant constitué de tous les aéroports du monde.
![ ](Page_d_accueil.png)

### **Pages de présentation** 
Nous avons choisi de mettre nos 4 pages de présentation au même endroit.
![ ](Page_about.png)
La page d'Ilyes:
![ ](Page_Ilyes.png)
Celle de Safwène:
![ ](Page_Safwene.png)
Celle de Nada:
![ ](Page_Nada.png)
Et celle d'Emeline:
![ ](Page_Emeline.png)

### **Page calculateur**
#### Cette nouvelle page permet de sélectionner deux aéroports dans des listes déroulantes et d'en afficher la distance.

### **Page émission**
#### Cette autre page permet, quant à elle, de sélectionner deux aéroports ainsi qu'un modèle d'avion, et d'en afficher les émissions de CO2. Elle permet également de comparer les émissions de ce vol avec d'autres émissions connues (tel que des trajets en voiture etc).

## **Architecture**
### **Utilisation du MVC**
Dans le cadre de notre application, nous avons structuré notre travail en suivant le modèle MVC.

La partie Model correspond principalement aux fichiers Python situés dans le dossier models.
Ces fichiers définissent les structures de données et les calculs nécessaires (par exemple pour les émissions, les aéroports, etc.).

La partie View correspond aux pages affichées à l’utilisateur.
Dans notre projet, elle est représentée par les fichiers HTML du dossier templates.

Le Controller fait le lien entre le modèle et la vue.
Dans notre application, il s’agit des routes et fonctions Python qui récupèrent les données depuis les modèles, les préparent, puis les transmettent aux templates HTML.

L’utilisation du modèle MVC nous a permis de :
- séparer clairement les responsabilités dans le code,
- faciliter les tests 
- travailler en parallèle sans se gêner.

## **Conclusion**
#A faire