# SoukConnect · Fiche du binôme avant remise

**État du dépôt.** La boutique fonctionne. Les tags historiques ne prouvent ni le déroulement d’une séance en binôme ni une approbation. Le code des deux stories et la référence CodePromo ont été préparés avec IA. En parler à l’enseignant avant de choisir les exercices de rattrapage.

## Zakaria Jafari · propriétaire

- [ ] Confirmer avec l’enseignant les comptes à inviter. Au dernier contrôle, seuls @zakariajafari47-source et @mlakhdissi avaient accès en écriture. Si l’enseignant est une autre personne, l’inviter. Pour le TP7, ajouter les membres désignés de l’autre binôme selon les consignes.
- [ ] Proposer au Product Owner l’US-32 (alerte de stock) ou une évolution personnelle. Exemple de démonstration du comportement actuel : 6 unités, commande de 2, alerte à 4. Faire valider le choix avant de commencer.
- [ ] Sur une nouvelle branche issue de main, développer sa contribution, ouvrir une PR, demander une revue à M. Lakhdissi et une au binôme croisé. Répondre aux remarques et conserver les liens. Relire la contribution de M. Lakhdissi.

## M. Lakhdissi · collaborateur en écriture

- [ ] Utiliser son propre compte @mlakhdissi et récupérer la dernière version de main.
- [ ] Proposer l’US-33 (recherche) ou une évolution personnelle au Product Owner. Exemple de démonstration du comportement actuel : « argan alimentaire » impose les deux mots, « emaille » trouve « émaillé ».
- [ ] Développer sa contribution dans une branche distincte, ouvrir sa propre PR et demander les deux revues. Relire la contribution de Zakaria en justifiant son avis et vérifier les corrections.

Cette répartition est proposée. Elle n’attribue pas aux étudiants les commits déjà produits. Les branches feature/us32-alerte-stock et feature/us33-recherche sont déjà intégrées. Une nouvelle PR utile doit porter sur un changement réel convenu avec le Product Owner.

## À faire ensemble

| Séance | Travail personnel attendu | Trace à conserver |
|---|---|---|
| TP1 à TP3 | Faire vérifier par l’enseignant l’historique initial, les rôles et la recevabilité des contributions IA. Expliquer les diagrammes, les paiements et le cycle de commande. | Accord sur le rattrapage des PR manquantes, journal IA complété avec vos propres décisions. |
| TP4 et TP5 | Faire le TD4 et les prédictions sans IA. Les mesures existent déjà. Demander un jeu ou des tailles inédits, consigner les prédictions avant l’essai, puis exécuter et expliquer les écarts. | docs/mesures/predictions_tp4.md et section 1 de rapport_tp5.md. Dater honnêtement les nouveaux essais. |
| TP6 | Prévoir 45 minutes sans IA ni autocomplétion IA. Alterner les rôles toutes les 10 minutes. Demander un sujet équivalent ou une base vierge, car la référence a déjà été vue. Un test à la fois, échec, correction, refactorisation puis commit au vert. | Historique réel, 14 cas du support ou équivalent validé. Examiner les alertes dans VS Code et expliquer les corrections dans la PR. |
| TP7 | Avec l’autre binôme, planifier, estimer, tenir le point quotidien et faire une revue croisée. Chacun montre sa story en deux minutes. Effectuer la rétrospective et consigner le nombre de fusions réelles pendant la séance. | Deux avis humains par PR, réponses, tests verts, docs/sprint.md et docs/revue-de-code.md. L’exercice de conflit local ne remplace pas une collaboration réelle. |
| TP8 | Préparer une soutenance de dix minutes. Montrer le parcours de Youssef puis la FAQ, défendre un choix de conception et reconnaître une limite. Confirmer la version à évaluer avec l’enseignant. | Liens des PR et du commit final. Les tags tp8 et v1.0.0 pointent vers la première livraison, pas vers les ajouts ultérieurs. |

**Règles de revue.** La consigne GitHub demande une approbation obligatoire et les trois contrôles Python. La consigne pédagogique demande également deux relecteurs humains. L’avis de l’IA ne remplace aucun des deux. Si le formateur exige une nouvelle livraison, convenir avec lui d’un nouveau tag au lieu de déplacer les anciens.

## Déroulé proposé pour les dix minutes

1. **0–2 min.** Montrer les coopératives et filtrer les produits.
2. **2–5 min.** Ajouter deux huiles ARG-250 et un amlou, puis montrer 388,80 DH de produits et 423,80 DH avec livraison. Utiliser uniquement des données fictives.
3. **5–7 min.** Poser une question sur le paiement en espèces, afficher la source et comparer les deux modes de réponse.
4. **7–9 min.** Expliquer la réservation du stock et le rétablissement du panier lors d’un refus. Montrer la CI et SonarQube.
5. **9–10 min.** Expliquer la perte de données au redémarrage et les limites de l’identité simulée.
