from decimal import Decimal

import pytest

from soukconnect.exceptions import PaiementRefuse
from soukconnect.paiement import (
    PaiementCarte,
    PaiementLivraison,
    PaiementMobile,
    PaiementVirement,
)


class FaussePasserelle:
    def __init__(self, accepte: bool):
        self.accepte = accepte

    def debiter(self, montant: Decimal, reference: str) -> bool:
        return self.accepte


def test_paiement_carte_accepte():
    paiement = PaiementCarte(FaussePasserelle(True))
    paiement.payer(Decimal("250"), "SC-1001")


def test_paiement_carte_refuse():
    paiement = PaiementCarte(FaussePasserelle(False))

    with pytest.raises(PaiementRefuse):
        paiement.payer(Decimal("250"), "SC-1002")


def test_paiement_virement_confirme():
    paiement = PaiementVirement()
    paiement.payer(Decimal("250"), "SC-1003")


def test_paiement_virement_non_confirme():
    paiement = PaiementVirement(confirme=False)

    with pytest.raises(PaiementRefuse):
        paiement.payer(Decimal("250"), "SC-1004")


def test_paiement_livraison_accepte():
    paiement = PaiementLivraison()
    paiement.payer(Decimal("250"), "SC-1005")


def test_paiement_mobile_confirme():
    paiement = PaiementMobile()
    paiement.payer(Decimal("250"), "SC-1006")


def test_paiement_mobile_refuse():
    paiement = PaiementMobile(confirme=False)

    with pytest.raises(PaiementRefuse):
        paiement.payer(Decimal("250"), "SC-1007")




