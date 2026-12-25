# Rapport de mesures · TP5

Binôme : Zakaria Jafari et M. Lakhdissi · 25 décembre 2026 · Intel i5-10310U, 32 Go, Python 3.14

## 1. Prédictions (partie individuelle sans IA, non renseignée)

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(…) | … unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(…) | … unités |
| Liste triée + bisect | O(…) | … unités |
| Construction de l'arbre avec des prix déjà triés | O(…) | doubler n multiplie le temps par … |


## 2. Mesures sur le poste Windows

Médianes de cinq séries, en millisecondes par requête. Les index sont construits avant le chronométrage.

```text
        n |    h |   linéaire |     arbre |    bisect   (ms/requête)
     1000 |   23 |     0.1420 |    0.0042 |    0.0010
    10000 |   30 |     1.4828 |    0.0043 |    0.0013
   100000 |   39 |    17.7975 |    0.0056 |    0.0026

Arbre dégénéré (prix insérés dans l'ordre croissant) :
  n =  1000 : hauteur  1000, construction en    170.8 ms
  n =  2000 : hauteur  2000, construction en    617.0 ms
  n =  4000 : hauteur  4000, construction en   2040.4 ms
Courbe enregistrée : docs\mesures\courbe_tp5.png
```

![Durée par requête en fonction du nombre de produits](courbe_tp5.png)

[Données CSV](resultats_tp5.csv) · [Mesures TP4](resultats_tp4.txt)

## 3. Lecture des résultats

Pour un catalogue cent fois plus grand, la durée du filtre linéaire est multipliée par 125,3. Celle de l’arbre est multipliée par 1,33 et celle de bisect par 2,6. L’arbre passe de 23 à 39 niveaux sur ces données aléatoires. La largeur de l’intervalle et le nombre de résultats comptent aussi. On ne peut pas déduire le coût d’une requête très large de cette seule expérience.

Avec des entrées déjà triées, la hauteur atteint 4 000 pour 4 000 prix. Doubler la taille multiplie le temps de construction par 3,61 puis 3,31. Chaque insertion parcourt alors toute la branche droite. Le parcours itératif évite la limite de récursion, sans corriger le déséquilibre.

Pour le filtre de 100 à 300 DH sur un catalogue rarement modifié, la liste triée et deux bornes bisect sont le meilleur choix mesuré. Avec des ajouts fréquents, un arbre équilibré éviterait les décalages de la liste. La version pédagogique ne garantit pas cet équilibre. Les comparaisons Decimal, les accès mémoire et les allocations peuvent influencer les constantes. Le protocole ne les isole pas.

Au TP4, pour 100 000 produits, l’index retrouve un SKU en 0,00014 ms contre 6,91872 ms pour le balayage. Vider toute la file prend 6,2647 ms avec deque contre 869,8772 ms avec pop(0), qui décale les éléments à chaque retrait. Les prédictions personnelles restent séparées de ces observations.
