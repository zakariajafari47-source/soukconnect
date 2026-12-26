# Revue technique locale · Codex

Cette revue automatisée ne vaut pas approbation par les deux relecteurs du TP7.

| Observation | Correction et preuve |
|---|---|
| La démonstration appelait payer sans moyen de paiement. | Injection de la passerelle simulée et exécution de test_demo.py. |
| L’alerte exposait stock, alors que le consommateur lisait stock_restant. | Alignement sur le contrat de test_api.py et contrôle du passage de 6 à 4 unités. |
| Une réindexation pouvait conserver les mots de l’ancien nom. | Suppression des anciennes associations vérifiée dans test_integration_locale.py. |
| Le filtre des instructions ignorait les titres de FAQ. | Filtrage du titre et du corps, avec un test de régression. |
| Le serveur de démonstration simule l’identité. | Réserver l’usage à localhost, sans données réelles. |

## Revue humaine en attente

Pour chaque story, consigner les deux relecteurs, le lien de PR, les lignes examinées, les remarques, les corrections et la décision. Vérifier les cas aux limites du stock, les mots vides et les tests de non-régression. Aucune approbation humaine n’est déclarée.


## Grille à dupliquer pour chaque PR

Indiquer le lien, le commit relu, l’auteur, les deux relecteurs et la date réelle.

| Critère | Question à examiner | Observation humaine et suite |
|---|---|---|
| Lisibilité | Les noms et les responsabilités sont-ils compréhensibles ? | À compléter |
| Correction | Que se passe-t-il au seuil exact, ou si aucun mot ne reste ? | À compléter |
| Conception | La modification préserve-t-elle les contrats des autres composants ? | À compléter |
| Sécurité | Des données personnelles ou des secrets apparaissent-ils dans les résultats ? | À compléter |
| Tests | Chaque scénario est-il vérifié, échec compris ? | À compléter |

Conclure par une décision motivée, la correction effectuée et le lien du nouveau commit. Comparer les avis humains à la revue IA et expliquer les suggestions retenues ou rejetées.
