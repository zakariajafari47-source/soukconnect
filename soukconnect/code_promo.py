"""Référence assistée par IA pour la boutique. Le kata en binôme reste distinct."""

import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.exceptions import ErreurSoukConnect
from soukconnect.outils import arrondir


class CodePromoInvalide(ErreurSoukConnect):
    """Le panier ne remplit pas les conditions de la promotion."""


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int
    expire_le: date | None = None
    montant_minimum: Decimal = Decimal("0")

    def __post_init__(self):
        saisie = self.code.strip()
        if not re.fullmatch(r"[a-zA-Z0-9]{4,20}", saisie):
            raise ValueError("Le code doit comprendre 4 à 20 lettres ou chiffres")
        object.__setattr__(self, "code", saisie.upper())
        if type(self.pourcentage) is not int or not 1 <= self.pourcentage <= 50:
            raise ValueError("Pourcentage entier de 1 à 50 attendu")
        if self.montant_minimum < 0:
            raise ValueError("Le minimum ne peut pas être négatif")

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide("Code promo expiré")
        if sous_total < self.montant_minimum:
            raise CodePromoInvalide(f"Le minimum est de {self.montant_minimum} DH")
        return arrondir(sous_total * self.pourcentage / 100)


@dataclass(frozen=True)
class RemiseCodePromo:
    code: CodePromo
    aujourd_hui: date

    def appliquer(self, montant: Decimal) -> Decimal:
        return montant - self.code.remise(montant, self.aujourd_hui)


PROMOTIONS = {
    p.code: p
    for p in (
        CodePromo("BIENVENUE", 10),
        CodePromo("GRANDPANIER", 20, montant_minimum=Decimal("500")),
    )
}


def choisir_remise(saisie: str | None, jour: date) -> RemiseCodePromo | None:
    if not saisie or not saisie.strip():
        return None
    promotion = PROMOTIONS.get(saisie.strip().upper())
    if promotion is None:
        raise CodePromoInvalide("Code promo inconnu")
    return RemiseCodePromo(promotion, jour)
