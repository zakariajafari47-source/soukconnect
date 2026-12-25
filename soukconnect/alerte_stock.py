"""US-32. Observer les ventes sans coupler la commande aux alertes."""

from dataclasses import dataclass

from soukconnect.commande import Commande
from soukconnect.produit import ProduitEnStock


@dataclass(frozen=True)
class Alerte:
    cooperative: str
    sku: str
    stock_restant: int


class AlerteStock:
    def __init__(self, seuil: int = 5):
        if seuil < 0:
            raise ValueError("Seuil négatif")
        self.seuil = seuil
        self.alertes: list[Alerte] = []

    def sur_commande_payee(self, commande: Commande) -> None:
        for ligne in commande.lignes:
            p = ligne.produit
            if isinstance(p, ProduitEnStock) and p.cooperative and p.stock < self.seuil:
                self.alertes.append(Alerte(p.cooperative.nom, p.sku, p.stock))
