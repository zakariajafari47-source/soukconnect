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