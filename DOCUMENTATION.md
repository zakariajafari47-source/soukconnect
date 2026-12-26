# SoukConnect · Compte rendu des TP M114

**25 décembre 2026 · Branche principale sur GitHub · Windows · Python 3.14.11**

La boutique fonctionne sur ce poste. La suite de 203 tests passe avec 95,69 % de couverture, branches comprises. Le parcours d’achat a également été vérifié dans un navigateur. La Quality Gate Sonar way est validée. [Rapport SonarQube](https://github.com/zakariajafari47-source/soukconnect/blob/main/docs/qualite/sonarqube.md) · [Tests GitHub Actions](https://github.com/zakariajafari47-source/soukconnect/actions/runs/51839912135).

## Dernière vérification

Le [guide des essais](docs/essais-tp8.md) permet de relancer Docker et Ollama. Les [résultats par question](docs/mesures/ollama.md) et les [captures du tableau SonarQube](docs/qualite/sonarqube.md) complètent les contrôles automatisés. Les travaux à faire en personne sont regroupés dans la [fiche du binôme](docs/a-terminer.md).

## Retrouver le travail

| Élément | Emplacement |
|---|---|
| Projet à ouvrir dans VS Code | `C:\dev\soukconnect-m114` |
| Branche principale | `main` |
| Dossier d’origine conservé avec ses modifications | `C:\dev\soukconnect` |
| Boutique locale | [http://127.0.0.1:8000/](http://127.0.0.1:8000/) |
| API interactive | [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) |
| Couverture par fichier | `htmlcov\index.html` dans le projet installé |

Le [support M114](https://claude.ai/artifact/LNRMTVvTSSTxeU6Jwjr1pE#poste) fournit les données de démonstration, les tests de référence, des modules Python, les gabarits et les trois fichiers web. La base Git provient du [dépôt SoukConnect](https://github.com/zakariajafari47-source/soukconnect), commit `f934a57`. La branche `feature/tp8-boutique` a été fusionnée dans `main` sans modifier les droits des collaborateurs.

## Relancer la démonstration

Si la boutique répond déjà, ouvrir le lien directement. Sinon, utiliser PowerShell.

```powershell
Set-Location C:\dev\soukconnect-m114
.\.venv\Scripts\python.exe -m uvicorn soukconnect.api:app --host 127.0.0.1 --port 8000
```

Le serveur conserve commandes, paniers et stocks en mémoire. Le redémarrer réinitialise les données. Le paiement utilise une passerelle simulée. N’utiliser aucune donnée bancaire ou personnelle réelle. Le serveur est réservé aux essais locaux, car l’identité est simulée et le back-office ne dispose pas d’une authentification de production.

Pour réinstaller depuis le ZIP, extraire le dossier, y ouvrir PowerShell puis exécuter les commandes suivantes avant de lancer Uvicorn.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Parcours vérifié dans la boutique

1. Ajouter deux huiles d’argan cosmétiques de 250 ml à 149,90 DH et un amlou de 300 g à 89 DH.
2. Vérifier le sous-total de 388,80 DH. Choisir la carte et utiliser uniquement le numéro fictif du support, `4111 1111 1111 1111`.
3. Cliquer sur **Commander**. La commande de test SC-1001 est passée au statut « payée ». Les 35 DH de livraison ont porté le total à **423,80 DH**, pour un délai annoncé de trois jours.
4. Constater que le panier est vide. Le stock d’huile est passé de 40 à 38 et celui d’amlou de 30 à 29.
5. Demander « Puis-je payer en espèces ? ». La réponse cite la rubrique « Moyens de paiement acceptés » de paiement.md et indique le plafond de 3 000 DH à la livraison.

## Vérification des codes promo

Une seconde démonstration a été réalisée après redémarrage. Deux huiles ARG-250 et le code BIENVENUE donnent 299,80 DH moins 29,98 DH, puis 35 DH de livraison. Le navigateur a confirmé 304,82 DH. Le code GRANDPANIER exige au moins 500 DH avant remise. La politique de remise est évaluée avant la réservation et le montant est figé. Deux tests vérifient qu’un code inconnu ou un panier trop petit ne modifient ni le stock ni le panier.

Les 14 cas du support ont été intégrés ensemble. Le premier essai a échoué, car le module était absent. La référence IA a ensuite passé les 14 cas et trois scénarios API supplémentaires. Ce travail ne reproduit pas la séance TDD en binôme.

## Travaux réalisés

| Étape | Travail et vérification |
|---|---|
| Poste et TP1 | Contrôle de Git, de VS Code, des extensions Python, Ruff et Sonar, puis création d’un environnement virtuel séparé. Le tag tp1 existait déjà. |
| TP2 | Conservation du modèle existant, de ses tests, des prix Decimal et du diagramme dans docs/conception. Sauvegarde du brouillon TP3 dans le commit local 603e906. Le premier essai a donné 59 réussites et une erreur dans la démo. |
| TP3 | Intégration des produits en stock, sur mesure et numériques, des remises et des quatre modes de paiement. La démo transmet désormais une passerelle simulée. Les tests de paiement ont été alignés sur le contrat des reçus du support. 83 tests réussis. |
| TP4 | Pile, file chaînée, file de préparation, historique d’annulation et de rétablissement, index par SKU et par coopérative. 99 tests réussis. |
| TP5 | Catégories, parcours en profondeur et en largeur, recherche par intervalle de prix et hauteur itérative. Mesure sur le poste, export CSV et graphique. 133 tests réussis. |
| TP6 | Fixtures, doublures de paiement, couverture des branches avec seuil de 80 %, configuration Ruff, GitHub Actions et SonarQube. 139 tests réussis à cette étape. Le kata sans IA reste individuel. |
| TP7 | Deux stories retenues pour les dépendances de la boutique. US-32 observe le stock après paiement. US-33 recherche tous les mots significatifs, sans tenir compte de la casse ni des accents. Branches séparées et fusion locale b1c0f3d. |
| TP8 | Services et dépôts en mémoire, API FastAPI versionnée, interface web, expédition, annulation, assistant et configuration Docker. Les 24 tests API couvrent notamment le refus du paiement, la restitution du panier, l’accès interdit et le conflit après expédition. |

### Décisions et corrections

Le domaine Python reste indépendant de la couche HTTP. Le schéma de réponse convertit les prix en centimes pour l’interface. La commande vérifie le changement de statut avant de débiter. Si le paiement échoue, le service annule la réservation et recrée les lignes du panier. La fiche docs/architecture.md détaille les limites de cette approche.

Au premier essai d’intégration, le consommateur attendait stock_restant alors que l’alerte exposait stock. La correction du modèle a résolu l’échec sans modifier le test d’acceptation. Une réindexation supprime également les associations de l’ancien nom du produit.

Pour reproduire le conflit du TP7, deux branches d’exercice ont modifié la même fin du README. Git a signalé le conflit. Les deux descriptions ont été conservées et les marqueurs retirés dans le commit f647a39. Cet exercice local ne constitue pas une revue entre étudiants.

### Mesures et assistant

Sur 100 000 articles, le filtre de prix a pris 17,7975 ms par requête par balayage, 0,0056 ms avec l’arbre et 0,0026 ms avec la liste triée et bisect. Les coûts de construction sont séparés. L’arbre non équilibré atteint une hauteur de 4 000 avec 4 000 prix insérés dans l’ordre. Voir docs/mesures/rapport_tp5.md, resultats_tp5.csv et courbe_tp5.png.

L’assistant construit un index TF-IDF des rubriques de la FAQ, écarte des instructions suspectes et refuse les réponses sous le seuil de 0,12. La question est limitée à 300 caractères. Le mode par défaut renvoie un passage et sa source, hors ligne.

Le premier essai a classé la bonne rubrique en tête pour 12 questions sur 14 et parmi les trois premières pour 14 sur 14. Les formulations sur la réception du colis et les retours personnalisés ont été précisées. Une quinzième question a été ajoutée. La bonne rubrique arrive maintenant en tête pour 15 cas sur 15. Ce résultat mesure le classement sur un petit jeu connu, pas l’exactitude de toute réponse future.

## Reproduire les contrôles

Depuis la racine du projet, dans un deuxième terminal PowerShell.

```powershell
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m soukconnect.demo
.\.venv\Scripts\ruff.exe check .
.\.venv\Scripts\ruff.exe format --check .
.\.venv\Scripts\python.exe -m pytest -q --cov --cov-report=term --cov-report=xml --cov-report=html
.\.venv\Scripts\python.exe -m mesures.mesure_tp4
.\.venv\Scripts\python.exe -m mesures.bench_tp5
.\.venv\Scripts\python.exe -m mesures.evaluer_assistant
node --check web/boutique.js
git log --graph --oneline --all -20
git diff --stat main...HEAD
```

Le dernier contrôle dans l’environnement réinstallé a donné **203 tests réussis en 8,61 s**, **95,69 %** de couverture et **72 fichiers** conformes au format Ruff. Aucune dépendance cassée ni erreur de syntaxe JavaScript détectée. Les sorties sont dans docs/mesures/tests_windows.txt et docs/mesures/evaluation_tp8.txt. Le ZIP contient les sources et les rapports. L’historique Git, l’environnement virtuel et les rapports HTML générés restent dans le dossier installé.

## À terminer avant une remise éventuelle

- **Travail sans IA.** Les prédictions TP4 et TP5 sont restées vierges. Les mesures ont déjà été faites. Pour respecter la chronologie demandée, convenir avec l’enseignant d’une nouvelle série avant de formuler des prédictions. Le kata TDD CodePromo du TP6 et ses tests successifs restent à réaliser sans IA. La référence assistée par IA de la branche de revue est déclarée dans IA.md.
- **Revue et attribution.** IA.md décrit la contribution de Codex, y compris le code produit au-delà des squelettes. Vérifier avec l’enseignant les parties recevables et être capable d’expliquer chaque changement. Le sprint, les décisions du Product Owner, les deux relectures et la rétrospective humaines ne sont pas validés.
- **Revue et livraison.** La fusion directe dans `main` et les étiquettes Git ne valent pas approbation par des relecteurs humains. Les revues pédagogiques restent à mener.
- **Démonstrations.** Le conteneur et le modèle local ont été testés. Le binôme doit encore présenter le produit et défendre ses choix. Les travaux postérieurs au tag v1.0.0 sont sur main. Les tags historiques restent inchangés.

## Résultats de qualité et redémarrage

La première analyse SonarQube a repéré une comparaison ambiguë dans le test des numéros de commande. Après séparation des deux objets, le second passage a trouvé zéro anomalie, vulnérabilité ou défaut de maintenabilité. Le taux de duplication est de 0 % et la couverture affichée de 95,7 %. Le README contient deux captures du tableau local. Le fichier docs/qualite/sonarqube.json contient les mesures et les trois conditions de la Quality Gate.

Le tableau de bord [SonarQube local](http://127.0.0.1:9002/dashboard?id=soukconnect) est accessible sur ce poste. Si le serveur est arrêté, lancer la commande ci-dessous dans une fenêtre PowerShell dédiée et laisser la fenêtre ouverte.

```powershell
wsl -d Ubuntu -- bash /mnt/c/dev/sonarqube-26.12.0.136340/demarrer.sh
```

Le serveur et sa base de démonstration sont dans /var/tmp/soukconnect-m114 sous WSL. L’archive du projet ne contient ni le serveur ni ses identifiants. Conserver les exports pour garder la trace des résultats.

## Repères Git

Les [étiquettes du dépôt](https://github.com/zakariajafari47-source/soukconnect/tags) identifient les étapes du projet. Les étiquettes tp2 à tp7 ont été ajoutées après coup aux commits correspondants.

| Étiquette | Commit ou étape |
|---|---|
| tp1 | bcb39d7 · Environnement et Git, étiquette conservée |
| tp2 | f934a57 · Modèle objet |
| tp3 | fa188b5 · Produits, paiements et remises |
| tp4 | 6450bd6 · Files et catalogue |
| tp5 | 5de99c3 · Arbres et mesures |
| tp6 | c043272 · Tests et couverture. La référence CodePromo a été ajoutée plus tard dans d5f7ef4. |
| tp7 | f647a39 · Résolution du conflit README après intégration des deux stories. Ce commit contient déjà les premiers travaux du TP8. |
| tp8 et v1.0.0 | Version intégrée sur main avec la boutique, les tests et les résultats SonarQube |
