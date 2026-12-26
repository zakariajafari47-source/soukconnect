# Cahier des charges et conception · SoukConnect for Books

## Périmètre

Comment permettre à deux lecteurs marocains de trouver un exemplaire disponible, de convenir d’une remise et de vérifier la réputation du vendeur sans service payant ? Une annonce décrit un exemplaire physique. Le règlement se fait entre personnes. La boutique des coopératives demeure la référence M114 pour les commandes, les paiements, les promotions, la livraison, les structures de données et la FAQ.

| Besoin | Critère de recette |
|---|---|
| Découverte | Un visiteur filtre par ville, état et prix, consulte les photos et trouve des titres proches. |
| Identité | Un lecteur vérifié publie et achète avec le même compte. Les coordonnées privées ne sont pas requises pour la remise. |
| Réservation | Deux acceptations concurrentes ne peuvent pas réserver le même exemplaire. |
| Messagerie | Seuls les participants consultent le fil et ses images. Une proposition contient une date future et un lieu. |
| Réputation | Un seul avis de l’acheteur est admis après confirmation des deux personnes. |
| Gouvernance | L’administrateur traite les signalements, justifie sa décision et peut restaurer une copie vérifiée hors ligne. |

Exigences transversales : zéro abonnement, exécution locale, persistance SQLite, français par défaut, anglais, arabe de droite à gauche, affichage mobile, validation serveur, historique et sauvegarde. Le contenu des utilisateurs conserve sa langue. Les mesures réelles figurent dans le [rapport de tests](TESTS.md).

## Cas d’utilisation

```mermaid
flowchart LR
V[Visiteur] --> A([Rechercher et consulter])
V --> B([Créer et vérifier un compte])
L[Lecteur connecté] --> A
L --> C([Publier et gérer ses livres])
L --> D([Demander ou décider un achat])
L --> E([Discuter et proposer un rendez-vous])
L --> F([Confirmer la remise])
L --> G([Signaler])
Acheteur --> H([Évaluer une remise terminée])
Admin --> I([Modérer et administrer])
Admin --> J([Sauvegarder et restaurer hors ligne])
```

## Classes du domaine

```mermaid
classDiagram
User "1" -- "1" Profile
User "1" -- "*" Listing : publie
Category "1" -- "*" Listing
Listing "1" -- "*" Image
User "1" -- "*" Favorite
Listing "1" -- "*" Favorite
User "1" -- "*" Thread : acheteur
Listing "1" -- "*" Thread
Thread "1" -- "*" Message
Thread "1" -- "*" Purchase
Listing "1" -- "*" Purchase
Purchase "1" -- "*" History
Purchase "1" -- "*" Meeting
Purchase "1" -- "0..1" Review
User "1" -- "*" Notice
User "0..1" -- "*" Audit
class Listing {
  title
  price
  condition
  state
  hidden
}
class Purchase {
  price
  state
  buyer_ok
  seller_ok
}
class Review {
  stars
  body
  hidden
}
```

## MCD

```mermaid
erDiagram
LECTEUR ||--o{ ANNONCE : publie
CATEGORIE ||--o{ ANNONCE : classe
LECTEUR }o--o{ ANNONCE : favorise
ANNONCE ||--o{ FIL : concerne
LECTEUR ||--o{ FIL : demande
FIL ||--o{ MESSAGE : conserve
FIL ||--o{ ACHAT : associe
ACHAT ||--o{ RENDEZ_VOUS : propose
ACHAT ||--o{ EVENEMENT : trace
ACHAT ||--o| AVIS : autorise
LECTEUR ||--o{ ALERTE : recoit
```

## MLD et modèle physique

Chaque table applicative possède une clé id. Les noms entre parenthèses désignent les références. Les classes héritant de Record enregistrent la création indexée en UTC. Les tables Django auth_user, auth_group, auth_permission et leurs jointures, django_content_type, django_session et django_migrations portent les comptes, droits, sessions et migrations. Le droit superutilisateur pilote la console. Les autres rôles découlent de la relation à l’annonce.

| Table SQLite, préfixe books_ | Relations et attributs |
|---|---|
| profile | (owner unique), city, phone, photo, verified, demo, muted JSON, epoch |
| category | fr unique, en, ar, rank |
| listing | (owner, category), title, author, isbn, description, price, condition, state, hidden, cover |
| image | (listing), path unique |
| favorite | (owner, listing) unique |
| thread | (listing, buyer) unique. Le vendeur est le propriétaire. |
| message | (thread, sender), body, photo, seen |
| purchase | (thread, listing), price figé, state, buyer_ok, seller_ok |
| history | (purchase, actor), event |
| meeting | (purchase, proposer), place, date, state |
| review | (purchase unique), stars de 1 à 5, body, hidden |
| notice | (owner, thread facultatif), event, detail, seen |
| report | (reporter facultatif), cible parmi listing, account, message ou review, reason, decision. La cible est contrôlée par le service. |
| audit | (actor facultatif), action, target |
| config | Ligne 1, keywords, publishing, announcement |
| attempt | key indexée pour le débit |

Une annonce a un prix positif et un état matériel de 0 à 3. Les index partiels limitent chaque fil à une demande active et chaque annonce à une seule vente acceptée ou terminée. Le service crée la demande à partir du fil pour garder les références cohérentes. L’effacement des annonces est logique. La suppression d’une catégorie référencée est protégée. Les [instructions SQLite](../schema.sql) et la [migration](../migrations/0001_initial.py) détaillent les index, types, références et contraintes.

## Séquence de vente

```mermaid
sequenceDiagram
actor A as Acheteur
participant API as Django
participant DB as SQLite
actor V as Vendeur
A->>API: request(id)
API->>DB: Fil, demande, historique et notification
V->>API: accept(id, purchase)
API->>DB: Transaction IMMEDIATE, réserver et refuser les autres
A->>API: propose(lieu, date)
V->>API: agree(meeting)
A->>API: confirm
API->>DB: buyer_ok
V->>API: confirm
API->>DB: seller_ok, completed, sold
A->>API: review
API->>DB: Avis unique
```

## Séquence d’identité

```mermaid
sequenceDiagram
actor L as Lecteur
participant D as Django
participant M as Dossier privé ou SMTP
L->>D: register
D->>M: Lien signé valable une heure
L->>D: verify avec le jeton
D->>D: Vérifier et incrémenter la version
L->>D: login
D-->>L: Session et nouveau jeton CSRF via init
```

## Architecture technique

```mermaid
flowchart TD
UI[Navigateur FR EN AR] -->|HTTP même origine| ASGI[Uvicorn et Django]
ASGI --> STATIC[WhiteNoise et illustrations SVG]
ASGI --> API[Comptes, catalogue, échanges, modération]
API --> DB[(SQLite)]
API --> FILES[Photos privées et courriels de test]
API -. option .-> SMTP[SMTP]
DB --> BK[Sauvegarde SQLite vérifiée]
CLI[Commande hors ligne] --> BK
CLI --> DB
```
