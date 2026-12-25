"""Abstractions et stratégies de paiement de SoukConnect."""

from abc import ABC, abstractmethod
from decimal import Decimal
from typing import Protocol

from soukconnect.exceptions import PaiementRefuse


class PasserelleBancaire(Protocol):
    """Contrat d'une passerelle bancaire."""

    def debiter(self, montant: Decimal, reference: str) -> bool:
        """Tente de débiter le montant et indique si l'opération réussit."""
        ...


class MoyenPaiement(ABC):
    """Interface commune à tous les moyens de paiement."""

    @abstractmethod
    def payer(self, montant: Decimal, reference: str) -> None:
        """Effectue le paiement ou lève une exception en cas de refus."""
        ...


class PaiementCarte(MoyenPaiement):
    """Paiement par carte bancaire via une passerelle."""

    def __init__(self, passerelle: PasserelleBancaire):
        self._passerelle = passerelle

    def payer(self, montant: Decimal, reference: str) -> None:
        if not self._passerelle.debiter(montant, reference):
            raise PaiementRefuse(
                f"Paiement par carte refusé pour la commande {reference}"
            )


class PaiementVirement(MoyenPaiement):
    """Paiement par virement bancaire."""

    def __init__(self, confirme: bool = True):
        self._confirme = confirme

    def payer(self, montant: Decimal, reference: str) -> None:
        if not self._confirme:
            raise PaiementRefuse(
                f"Virement non confirmé pour la commande {reference}"
            )


class PaiementLivraison(MoyenPaiement):
    """Paiement à la livraison."""

    def payer(self, montant: Decimal, reference: str) -> None:
        pass


class PaiementMobile(MoyenPaiement):
    """Paiement via un portefeuille mobile."""

    def __init__(self, confirme: bool = True):
        self._confirme = confirme

    def payer(self, montant: Decimal, reference: str) -> None:
        if not self._confirme:
            raise PaiementRefuse(
                f"Paiement mobile refusé pour la commande {reference}"
            )
