# SoukConnect · Résultats SonarQube

![SoukConnect 1.0.0 — Quality Gate réussie](sonarqube-gate.jpg)

![Indicateurs du code complet](sonarqube-mesures.jpg)

Ces deux captures montrent le tableau de bord local après l’analyse du [commit 4d75fdb](https://github.com/zakariajafari47-source/soukconnect/commit/4d75fdbb05954b04eef61452b0e9a739d8d022dc). Le [fichier JSON](sonarqube.json) reprend les mesures de l’API. La première capture montre le résultat global de la porte de qualité. La seconde montre les notes et la couverture de l’ensemble du code.

## Résultats sur l’ensemble du projet analysé

| Indicateur | Valeur |
|---|---:|
| Fichiers Python analysés dans soukconnect et tests | 48 |
| Lignes de code hors commentaires | 1 671 |
| Couverture SonarQube | 95,7 % |
| Lignes à couvrir / non couvertes | 1 434 / 45 |
| Lignes dupliquées | 0,0 % |
| Anomalies / vulnérabilités / défauts de maintenabilité | 0 / 0 / 0 |
| Points sensibles de sécurité | 0 |
| Fiabilité / sécurité / maintenabilité | A / A / A |

Le scanner PySonar 1.11.0.6012 a importé coverage.xml produit par pytest-cov. Le [rapport des tests](../mesures/tests_windows.txt) indique 203 réussites et 95,69 % avec les branches. L’affichage de SonarQube est arrondi à une décimale. Le périmètre Sonar couvre le Python du domaine, de l’API et des tests. Le JavaScript est vérifié séparément par Node.

## Correction et nouveau code

La première analyse, sur d5f7ef4, signalait une anomalie de fiabilité S5863 dans tests/test_commande.py. Deux appels de création identiques figuraient dans la même assertion. Le test crée maintenant deux commandes nommées et compare leurs numéros. La règle reste active. La nouvelle analyse ne relève plus cette anomalie.

### Conditions de Sonar way sur le nouveau code

| Indicateur | Mesure | Seuil |
|---|---:|---:|
| Couverture | 95,8 % | ≥ 80 % |
| Duplication | 0,0 % | ≤ 3 % |
| Nouvelles anomalies | 0 | 0 |

La comparaison utilise la version précédente 0.1.0. Le rapport porte sur la version 1.0.0. L’identifiant d’analyse est `37807624-dd3b-4100-a8d7-90019380083d`. Aucun point sensible n’attend de revue.

### Atelier de diagnostic TP6

Le projet livré ne comptait plus de signalement à corriger. Pour observer les règles sans dégrader la boutique, un projet local distinct, `soukconnect-labo-tp6`, a servi à deux analyses d’exemples volontairement incorrects. Les quatre alertes de la première analyse ont disparu après les corrections suivantes.

| Règle | Exemple et correction |
|---|---|
| S1862 | Deux branches vérifiaient la même condition. Un seul test impose une quantité positive et inférieure ou égale au stock. |
| S3516 | La fonction de livraison renvoyait systématiquement 35. Elle renvoie maintenant 0 au-delà de 500 DH. |
| S3923 | Les deux branches identiques du calcul des frais ont été remplacées par une expression conditionnelle. |
| S1764 | Le SKU était comparé à lui-même. La comparaison utilise désormais le SKU attendu. |

Analyses locales du laboratoire : `d0756b67-a255-4a44-979e-08a369699c1a` puis `bdc3e3c6-1ce4-4b48-b35a-79a71318673c`. Ces exercices ne sont pas des défauts découverts dans SoukConnect. La correction S5863 du projet réel est décrite plus haut.

## Reproduction

Le serveur Community Build 26.12.0.136340 fonctionne sous Ubuntu WSL 2 avec Temurin 25 et une base H2 de démonstration. La machine Windows atteint le [tableau local](http://127.0.0.1:9002/dashboard?id=soukconnect) par un relais de boucle locale vers le port 9000 de WSL. Ce lien nécessite le poste et une connexion à SonarQube.

Dans PowerShell, à la racine du projet avec l’environnement virtuel activé, utiliser un jeton d’analyse du projet soukconnect fourni par la variable SONAR_TOKEN de la session. Aucun jeton n’est nécessaire pour lire le rapport.

```powershell
python -m pip install pysonar==1.11.0.6012
python -m pytest -q --cov --cov-report=xml --cov-report=term
pysonar --sonar-host-url=http://127.0.0.1:9002 --sonar-project-key=soukconnect --skip-jre-provisioning
```

La dernière option suppose que Java est accessible dans le PATH. Vérifier la fin du traitement dans le tableau de bord. Les jetons temporaires utilisés pour les analyses ont été révoqués. [GitHub Actions](https://github.com/zakariajafari47-source/soukconnect/actions/runs/51839912135) exécute les tests et les contrôles de style indépendamment du serveur local.
