"""Contrôle d'une instance locale de démonstration isolée, sans paiement réel."""

import json
from urllib.request import Request, urlopen

BASE = "http://127.0.0.1:18000"


def api(route: str, corps=None, methode=None):
    requete = Request(
        BASE + "/api/v1" + route,
        data=None if corps is None else json.dumps(corps).encode(),
        headers={"Content-Type": "application/json"},
        method=methode,
    )
    with urlopen(requete, timeout=10) as reponse:
        return None if reponse.status == 204 else json.load(reponse)


def main():
    with urlopen(BASE + "/", timeout=10) as page:
        assert b"SoukConnect" in page.read()
    with urlopen(BASE + "/openapi.json", timeout=10) as schema:
        assert "/api/v1/commandes" in json.load(schema)["paths"]
    produits = api("/produits")
    assert len(produits) == 12
    stock = api("/produits/ARG-250")["stock"]
    panier = api("/paniers", {})["id"]
    api(f"/paniers/{panier}/lignes", {"sku": "ARG-250", "quantite": 2})
    commande = api(
        "/commandes", {"panier_id": panier, "moyen": "livraison", "code_promo": "BIENVENUE"}
    )
    try:
        assert commande["total"] == 30482
        assert api("/produits/ARG-250")["stock"] == stock - 2
        assert not api(f"/paniers/{panier}")["lignes"]
    finally:
        api("/commandes/" + commande["numero"], methode="DELETE")
    assert api("/produits/ARG-250")["stock"] == stock
    reponse = api("/assistant/questions", {"question": "Puis-je payer en espèces ?"})
    assert reponse["sources"][0].startswith("paiement.md")
    print("Interface et OpenAPI accessibles. Catalogue de 12 produits.")
    print(f"Commande {commande['numero']} à 304,82 DH puis annulation. Stock restauré à {stock}.")
    print("Assistant extractif vérifié.", reponse["sources"][0])


if __name__ == "__main__":
    main()
