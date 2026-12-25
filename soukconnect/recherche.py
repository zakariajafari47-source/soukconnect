"""US-33. Index inversé des noms de produits."""

from collections import defaultdict

from soukconnect.outils import mots_normalises, sans_accents
from soukconnect.produit import Produit


def _termes(texte: str) -> set[str]:
    return set(mots_normalises(texte)) - set(
        ["a", "au", "aux", "d", "de", "des", "du", "en", "et", "l", "la", "le", "les", "un", "une"]
    )


class IndexTexte:
    def __init__(self):
        self._par_mot: dict[str, set[str]] = defaultdict(set)
        self._produits: dict[str, Produit] = {}
        self._termes: dict[str, set[str]] = {}

    def indexer(self, produit: Produit) -> None:
        sku = produit.sku
        for ancien in self._termes.get(sku, ()):
            self._par_mot[ancien].discard(sku)
        self._produits[sku] = produit
        self._termes[sku] = _termes(produit.nom)
        for mot in self._termes[sku]:
            self._par_mot[mot].add(sku)

    def rechercher(self, texte: str) -> list[Produit]:
        mots = _termes(texte)
        if not mots:
            return []
        skus = set.intersection(*(self._par_mot.get(mot, set()) for mot in mots))
        return sorted(
            (self._produits[s] for s in skus), key=lambda p: (sans_accents(p.nom).casefold(), p.sku)
        )
