# SoukConnect for Books

[Guide de démarrage](books/README.md) · [Cahier des charges et UML](books/docs/ACADEMIE.md) · [Tests Books](books/docs/TESTS.md) · [Présentation](books/docs/SOUTENANCE.md)

![SoukConnect for Books sur ordinateur](books/docs/store.jpg)

Depuis la racine avec Python 3.14 et l’environnement virtuel activé, installer et lancer la nouvelle application.

```powershell
python -m pip install -r requirements-books.txt
python manage.py startbooks --demo
```

Ouvrir [la boutique de livres](http://127.0.0.1:8100). Les liens de vérification locale arrivent dans le dossier privé books-data/mail. Les cinq profils de démonstration sont fictifs. Pour tester une remise, créer deux comptes dans deux profils de navigateur.

## Boutique des coopératives · TP1 à TP8

Les résultats SonarQube et la couverture ci-dessous concernent la boutique artisanale. Les deux applications fonctionnent indépendamment.
Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.
Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).

[![SonarQube · Quality Gate réussie](docs/qualite/sonarqube-gate.jpg)](docs/qualite/sonarqube.md)

[![Sécurité, fiabilité et maintenabilité A · couverture 95,7 %](docs/qualite/sonarqube-mesures.jpg)](docs/qualite/sonarqube.md)

**203 tests réussis** sur le poste. [GitHub Actions](https://github.com/zakariajafari47-source/soukconnect/actions/runs/51839912135) a validé Python 3.12, 3.14 et 3.15. Consulter le [rapport SonarQube](docs/qualite/sonarqube.md), le [compte rendu](DOCUMENTATION.md) et le [journal IA](IA.md).

[Essais Docker et Ollama](docs/essais-tp8.md) · [Actions du binôme](docs/a-terminer.md) · [Comparaison des réponses](docs/mesures/ollama.md)

## Essai rapide

Ajouter deux huiles cosmétiques de 250 ml et saisir **BIENVENUE** dans le panier. Les 299,80 DH deviennent 269,82 DH après remise. Avec 35 DH de livraison, le total attendu est de 304,82 DH. **GRANDPANIER** offre 20 % dès 500 DH avant remise. Les codes sont une référence assistée par IA, distincte du kata en binôme.

## Binôme du dépôt

Zakaria Jafari (@zakariajafari47-source) et M. Lakhdissi.

## Fonctionnalités du sprint

- US-32 · Alerte de stock bas après paiement
- US-33 · Recherche par mots-clés sans accents ni majuscules

Le conflit README de l’exercice a été résolu en conservant les deux entrées dans le commit f647a39.

## Installer depuis le dossier extrait

```powershell
py -3.14 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m uvicorn soukconnect.api:app --host 127.0.0.1 --port 8000
```

Les commandes suivantes supposent l’environnement activé. Utiliser uniquement des données de test.

## Lancer

| Pour… | Commande | Puis ouvrir |
|---|---|---|
| les tests et la couverture | `python -m pytest --cov --cov-report=html` | `htmlcov/index.html` |
| l'application | `uvicorn soukconnect.api:app --reload` | http://127.0.0.1:8000/ |
| la documentation de l'API | (application lancée) | http://127.0.0.1:8000/docs |
| l'évaluation de l'assistant | `python -m mesures.evaluer_assistant` | |
| les mesures du TP5 | `python -m mesures.bench_tp5` | `docs/mesures/` |

## API REST (`/api/v1`)

| Méthode | Ressource | Action | Succès | Erreurs |
|---|---|---|---|---|
| GET | `/produits?q=&categorie=&prixMin=&prixMax=` | Lister et filtrer (prix en centimes) | 200 | 422 |
| GET | `/produits/{sku}` | Détail d'un produit | 200 | 404 |
| GET | `/categories` | Arbre des catégories | 200 | |
| POST | `/paniers` | Créer un panier | 201 | |
| GET | `/paniers/{id}` | Consulter le panier | 200 | 404 |
| POST | `/paniers/{id}/lignes` | Ajouter un produit | 200 | 404, 409 stock, 422 |
| DELETE | `/paniers/{id}/lignes/{sku}` | Retirer un produit | 200 | 404 |
| POST | `/commandes` | Commander et payer | 201 | 400, 402 refus, 409 |
| GET | `/commandes/{numero}` | Détail (en-tête `X-Client-Email`) | 200 | 403, 404 |
| POST | `/commandes/{numero}/expedition` | Expédier (back-office) | 200 | 409 |
| DELETE | `/commandes/{numero}` | Annuler | 204 | 409 déjà expédiée |
| POST | `/assistant/questions` | Question à l'assistant | 200 | 422 |

## Architecture

```mermaid
flowchart LR
  web[web/ · HTML, CSS, JS] -->|fetch JSON| api[api.py · routes, DTO]
  api --> services[service_commande · service_catalogue]
  services --> domaine[Domaine : Produit, Panier, Commande, Paiement…]
  services --> depots[depots.py · en mémoire]
  api --> assistant[assistant.py · RAG]
  assistant --> faq[(donnees/faq/*.md)]
```

Patterns utilisés : Strategy (remises, générateur de l'assistant), Factory (moyens de paiement), Facade (`ServiceCommande`), Observer (alerte de stock), Command (annulation du panier), Composite (catégories), Repository et DTO.

## Assistant client

Recherche des passages par TF-IDF dans `donnees/faq/`, puis réponse extractive citant sa source ; refus poli sous un seuil de pertinence ; passages contenant des instructions filtrés (injection de prompt). Option : générateur local Ollama (`GenerateurOllama`), aucune donnée ne quitte le poste.
Évaluation sur 15 questions de référence : hit@1 = 100 %, hit@3 = 100 % (seuils vérifiés par `tests/test_assistant.py`).

## Limites connues

- Données en mémoire : tout est perdu au redémarrage (une base PostgreSQL viendrait derrière les dépôts).
- Pas d'authentification réelle : l'en-tête `X-Client-Email` simule l'identité.
- Accès concurrents au stock non protégés (une base ferait la réservation dans une transaction).

## Structure

```
soukconnect/   code de l'application (domaine, services, API, assistant)
tests/         tests automatisés (pytest)
web/           interface du TP8
donnees/       documents de la boutique, jeu d'évaluation, produits.json
mesures/       scripts de mesure (TP4, TP5) et d'évaluation (TP8)
docs/          conception, mesures, revues, sprint
IA.md          journal d'utilisation de l'IA
```
