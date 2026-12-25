# Décision technique du TP8

FastAPI réutilise les classes Python du domaine et expose le contrat OpenAPI sur /docs. Les schémas Pydantic valident les entrées et convertissent les montants en centimes. Les services travaillent en Decimal. Les routes ne calculent ni remises ni frais.

ServiceCatalogue combine les résultats de l’index de prix, du classement par catégorie et de l’index inversé. Les données de démonstration sont fixées au démarrage. Si les prix changent, il faut mettre à jour les index.

ServiceCommande orchestre la réservation, le paiement simulé, l’enregistrement et la notification. En cas de refus, il annule et reconstitue le panier. Une transaction en base et une gestion de l’idempotence seraient nécessaires pour traiter des commandes concurrentes en production.

La FAQ est chargée depuis des documents locaux. Le mode extractif par défaut facilite la vérification des réponses. Le générateur Ollama est facultatif. Les routes administratives ne sont pas protégées par une authentification réelle. Le serveur doit rester local.
