# Journal IA

Règle d'or : je dois pouvoir expliquer chaque ligne que je commite.
Une entrée par usage en zone orange (et par usage notable en zone verte).

| Date | TP | Outil | Prompt (résumé) | Gardé | Modifié ou rejeté, et pourquoi | Vérifié par |
|---|---|---|---|---|---|---|
| 2026-09-15 | TP1 | Assistant de l'établissement | « Explique la différence entre git add et git commit » | L'explication des zones | Rien : confirmée par le chapitre 2 de Pro Git | Lecture de la doc |
| 2026-12-18 | TP2 | Assistant autorisé | « Modélise les produits et les paiements de SoukConnect en Python orienté objet. » | Le modèle de produits basé sur des objets métier distincts et des prix en `Decimal` | Aucun défaut de la liste n'est présent tel quel ; voir l'analyse ci-dessous. Le paiement reste à modéliser explicitement. | Lecture de `soukconnect/produit.py`, `soukconnect/commande.py` et recherche dans `soukconnect/` |

## Analyse du modèle produits et paiements

Prompt utilisé : « Modélise les produits et les paiements de SoukConnect en Python orienté objet. »

Dans le code examiné, je n'ai pas trouvé d'héritage sur quatre niveaux ni de classe fourre-tout `GestionnaireBoutique`. Les prix des produits, lignes de commande et totaux utilisent `Decimal`, pas `float`. Les propriétés sont principalement en lecture seule ; les propriétés modifiables de `Produit` valident le nom et le prix au lieu d'ajouter des accesseurs sans comportement. Les noms métier (`Produit`, `Commande`, `LigneCommande`, etc.) sont précis. Les quelques tests `isinstance` servent à valider des types ou l'égalité d'objets, et non à remplacer le polymorphisme d'une sélection de comportements.

Le manque concret est le paiement : `Commande.payer()` ne fait que changer le statut de la commande. Il n'existe pas d'objet paiement, de moyen de paiement, ni de résultat ou référence de transaction. J'aurais modélisé un `Paiement` lié à une commande, avec montant et statut explicites, et fait évoluer la commande uniquement après confirmation du paiement. Si plusieurs moyens de paiement sont prévus, j'utiliserais un contrat commun et leur polymorphisme plutôt qu'une chaîne de `if isinstance(...)`. Je garderais les classes ciblées et les prix en `Decimal`, sans introduire de hiérarchie ou de gestionnaire générique sans besoin métier.

## Intégration locale du 25 décembre 2026

Demande initiale résumée : réaliser les TP SoukConnect sur le poste et documenter les opérations. L’utilisateur a demandé de garder le résultat local. Codex a produit du code fonctionnel en plus des squelettes. Cette contribution dépasse une simple relecture et doit être discutée avec l’enseignant avant remise.

| TP | Outil et tâche | Élément retenu | Ajustement ou limite | Vérification |
|---|---|---|---|---|
| 1–2 | Codex, diagnostic | Copie isolée du dépôt et du brouillon | Aucun écrasement du dossier initial | Historique Git, test initial |
| 3 | Codex, intégration métier | Produits, stratégies, reçus | Remplacement des signatures incompatibles avec le support | 83 tests et démo |
| 4–5 | Codex, structures et mesures | Files, arbres et mesures réelles | Aucune prédiction personnelle rédigée à rebours | 133 tests, CSV et courbe |
| 6 | Codex, qualité | Fixtures, doublures et CI | Kata individuel sans IA laissé à réaliser | 139 tests à cette étape |
| 7 | Codex, implémentation et revue | US-32 et US-33, exercice de conflit | Pas de relecteur humain simulé | Tests d’acceptation et intégration |
| 8 | Codex, API et évaluation | Routes, interface du support, FAQ et rapport | Correction du nom stock_restant et des deux passages mal classés | 180 tests, achat fictif et 15 questions |


## Suite de la demande · publication dans le même dépôt

Le projet a ensuite été publié sur une branche de revue à la demande de l’utilisateur. La référence IA ne vaut pas validation des exercices « IA éteinte ».

| Date | TP | Outil | Demande | Apport retenu | Limite ou correction | Vérification |
|---|---|---|---|---|---|---|
| 25/12/2026 | 6 et 8 | Codex | Compléter les fonctions restantes | CodePromo, adaptation Strategy, formulaire et API | 14 tests fournis intégrés en bloc, sans prétendre à une séance TDD en binôme | 14 tests métier, 3 tests API et achat fictif à 304,82 DH |
| 25/12/2026 | 6 | Codex et SonarQube | Analyser le dépôt localement | Community Build sous WSL, correction S5863 | Test rendu explicite, sans désactiver la règle | Quality Gate OK et 95,5 % de couverture |
| 25/12/2026 | 7 et 8 | Codex | Montrer les résultats dans le dépôt existant | CI sur trois versions Python et rapport exporté | Aucune revue humaine ou fusion simulée | GitHub Actions et docs/qualite/sonarqube.json |


## Vérifications complémentaires du 25 décembre 2026

| Demande à Codex | Travail retenu | Limites et contrôle |
|---|---|---|
| Capturer les résultats SonarQube | Nouvelle analyse et deux captures du tableau de bord | 95,7 % sur le projet, 95,8 % sur le nouveau code. Les quatre alertes provoquées à titre pédagogique sont isolées du vrai projet. |
| Tester Docker et Ollama | Image allégée, test de commande et comparaison de 15 questions avec qwen3.5:9b | Le repli automatique est désactivé dans la comparaison. Deux reformulations demandent une lecture critique. Voir docs/mesures/ollama.md. |
| Préparer le travail en binôme | Grilles et rôles proposés | Les prédictions, la séance sans IA, les décisions et les avis restent à produire par les étudiants. |

## Extension hors barème · SoukConnect for Books

Codex a réalisé l’extension à partir du cahier des charges fourni par Zakaria. La conception Django et SQLite, les écrans et illustrations, les traductions, les tests et les guides ont été générés avec IA. Les recommandations de l’application reposent sur des règles locales. Les soutenances, exercices sans IA et revues humaines restent à effectuer par les participants. La nouvelle application ne modifie ni le domaine métier historique ni les notes SonarQube des TP. Voir [les limites et les résultats vérifiés](books/docs/TESTS.md).
