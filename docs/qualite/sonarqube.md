# SoukConnect · Résultats SonarQube

![Synthèse calculée à partir de l’API locale](sonarqube.svg)

La Quality Gate **Sonar way** a réussi le 25 décembre 2026 sur le [commit 0628745](https://github.com/zakariajafari47-source/soukconnect/commit/06287458bbf4bdcbc006ba6b3b87b189987fc80c). Le graphique résume les données de l’API. Les [valeurs exportées](sonarqube.json) permettent de vérifier les chiffres sans accéder au poste.

## Résultats sur l’ensemble du projet analysé

| Indicateur | Valeur |
|---|---:|
| Fichiers Python analysés dans soukconnect et tests | 48 |
| Lignes de code hors commentaires | 1 659 |
| Couverture SonarQube | 95,5 % |
| Lignes à couvrir / non couvertes | 1 422 / 48 |
| Lignes dupliquées | 0,0 % |
| Anomalies / vulnérabilités / défauts de maintenabilité | 0 / 0 / 0 |
| Points sensibles de sécurité | 0 |
| Fiabilité / sécurité / maintenabilité | A / A / A |

Le scanner PySonar 1.11.0.6012 a importé coverage.xml produit par pytest-cov. Le [rapport des tests](../mesures/tests_windows.txt) indique 197 réussites et 95,47 % avec les branches. L’affichage de SonarQube est arrondi à une décimale. Le périmètre Sonar couvre le Python du domaine, de l’API et des tests. Le JavaScript est vérifié séparément par Node.

## Correction et nouveau code

La première analyse, sur d5f7ef4, signalait une anomalie de fiabilité S5863 dans tests/test_commande.py. Deux appels de création identiques figuraient dans la même assertion. Le test crée maintenant deux commandes nommées et compare leurs numéros. La règle reste active. La nouvelle analyse ne relève plus cette anomalie.

Par rapport à cette première analyse, la porte de qualité a évalué deux conditions. Le nombre de nouvelles anomalies est de 0 pour une limite de 0 et le taux de duplication du nouveau code est de 0 % pour un maximum de 3 %. La couverture globale est mesurée séparément. Le seuil de 80 % est imposé par pytest-cov.

## Reproduction

Le serveur Community Build 26.12.0.136340 fonctionne sous Ubuntu WSL 2 avec Temurin 25 et une base H2 de démonstration. La machine Windows atteint le [tableau local](http://127.0.0.1:9002/dashboard?id=soukconnect) par un relais de boucle locale vers le port 9000 de WSL. Ce lien nécessite le poste et une connexion à SonarQube.

Dans PowerShell, à la racine du projet avec l’environnement virtuel activé, utiliser un jeton d’analyse du projet soukconnect fourni par la variable SONAR_TOKEN de la session. Aucun jeton n’est nécessaire pour lire le rapport.

```powershell
python -m pip install pysonar==1.11.0.6012
python -m pytest -q --cov --cov-report=xml --cov-report=term
pysonar --sonar-host-url=http://127.0.0.1:9002 --sonar-project-key=soukconnect --skip-jre-provisioning
```

La dernière option suppose que Java est accessible dans le PATH. Vérifier la fin du traitement dans le tableau de bord. Les jetons temporaires utilisés pour les analyses ont été révoqués. [GitHub Actions](https://github.com/zakariajafari47-source/soukconnect/actions/runs/51836935898) exécute les tests et les contrôles de style indépendamment du serveur local.
