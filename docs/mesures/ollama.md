# TP8 · Comparaison sur les 15 questions du support enrichi

Le 25 décembre 2026, les 15 questions ont reçu une réponse du modèle local **qwen3.5:9b**. Le test strict échoue en cas de génération vide ou incomplète. Il ne peut pas masquer une erreur en renvoyant le texte de la FAQ.

| Critère | Extraction | Ollama |
|---|---:|---:|
| Questions traitées | 15/15 | 15/15 |
| Source attendue classée première | 15/15 | 15/15 |
| Temps médian par question | 0,173 ms | 33,35 s |
| Temps minimal | 0,163 ms | 23,96 s |
| Temps maximal | 0,217 ms | 74,34 s |
| Passages utilisés | 1 | 1 à 3 |

## Interprétation

Le moteur TF-IDF est commun aux deux modes. Les 15 premiers résultats correspondent aux sources attendues. Ce résultat porte sur la recherche documentaire. Le mode extractif reprend le premier passage, tandis que le modèle peut ajouter ou omettre des informations.

La lecture des réponses par Codex relève la bonne information principale dans les 15 cas, avec deux réserves de formulation ou de fidélité aux extraits. Pour la question 13, les 8 % sont corrects, mais « ce montant » peut désigner la commission au lieu du solde revenant à la coopérative. À la question 14, la gestion des contacts par la coopérative n’est pas établie par la FAQ. Les pages « Mes commandes » et « Contacter la coopérative » évoquées par les documents du support ne font pas partie de l’interface de démonstration. Les résultats ne constituent pas une notation indépendante.

Sur ce poste, conserver le mode extractif pour la démonstration rapide. Ollama apporte une reformulation, au prix d’une attente nettement plus longue. Mesures séquentielles sur CPU, avec le premier chargement et d’autres travaux en cours sur le PC. Une mesure par question, sans transport HTTP de la boutique. Le temps d’Ollama inclut l’appel local au modèle. Température 0,1, contexte 2 048 jetons, raisonnement long désactivé. Le modèle a été chargé depuis le poste.

## Détail vérifiable

### 1. Combien de jours pour recevoir mon colis ?

**Extraction · 0,181 ms** — Quand vais-je recevoir mon colis ? Les produits en stock sont expédiés sous 24 heures ouvrées et livrés en 3 jours en moyenne partout au Maroc. Les produits sur mesure, comme les tapis aux dimensions du client, sont fabriqués à la commande : comptez le délai de fabrication indiqué sur la fiche, puis 3 jours de transport.

**Ollama · 74,34 s** — Les produits en stock sont livrés en moyenne en 3 jours après l'expédition. Pour les articles sur mesure, ajoutez le délai de fabrication indiqué sur la fiche à ces 3 jours de transport. Vous recevrez un numéro de suivi par e-mail dès l'expédition pour suivre votre colis.

**Passages proposés au modèle** — livraison.md › Délais de livraison · retours.md › Retourner un article · livraison.md › Suivi du colis

### 2. La livraison est-elle gratuite ?

**Extraction · 0,189 ms** — La livraison coûte 35 DH par commande. Elle est offerte au-delà de 500 DH d'achat. Les ateliers en ligne et les guides numériques ne sont pas expédiés : aucun frais de livraison ne s'applique.

**Ollama · 49,95 s** — Oui, la livraison est offerte pour les commandes dépassant 500 DH d'achat. Elle coûte 35 DH par commande dans le cas contraire. Les ateliers en ligne et les guides numériques ne sont pas expédiés, donc aucun frais de livraison ne s'applique à ces produits.

**Passages proposés au modèle** — livraison.md › Frais de livraison · livraison.md › Livraison à l'étranger · paiement.md › Moyens de paiement acceptés

### 3. Comment suivre mon colis ?

**Extraction · 0,168 ms** — Dès l'expédition, vous recevez par e-mail un numéro de suivi du transporteur. Vous pouvez aussi suivre votre colis depuis la page « Mes commandes », avec le numéro de commande au format SC-1234.

**Ollama · 30,29 s** — Vous recevez un numéro de suivi par e-mail dès l'expédition. Vous pouvez également consulter votre colis sur la page « Mes commandes » en utilisant le numéro de commande au format SC-1234.

**Passages proposés au modèle** — livraison.md › Suivi du colis

### 4. Livrez-vous à l'étranger ?

**Extraction · 0,171 ms** — Pour le moment, SoukConnect livre uniquement au Maroc. La livraison vers l'Europe est prévue pour une prochaine version.

**Ollama · 24,08 s** — Non, pour le moment SoukConnect livre uniquement au Maroc. La livraison vers l'Europe est prévue pour une prochaine version. Je ne peux pas confirmer de livraisons dans d'autres pays en dehors de ces informations.

**Passages proposés au modèle** — livraison.md › Livraison à l'étranger

### 5. Puis-je retourner un tapis sur mesure ?

**Extraction · 0,180 ms** — Peut-on retourner une création personnalisée ? Les produits sur mesure, comme un tapis tissé aux dimensions demandées, ne sont ni repris ni échangés. Les produits cosmétiques ouverts, comme une huile d'argan dont le flacon a été entamé, ne peuvent pas être retournés pour des raisons d'hygiène.

**Ollama · 43,37 s** — Non, vous ne pouvez pas retourner une création personnalisée comme un tapis tissé aux dimensions demandées. Ces produits sur mesure ne sont ni repris ni échangés selon notre politique de retour. Seuls les articles non utilisés et dans leur emballage d'origine peuvent être retournés sous 7 jours après réception.

**Passages proposés au modèle** — retours.md › Articles qui ne peuvent pas être retournés · retours.md › Retourner un article · livraison.md › Délais de livraison

### 6. Combien de jours ai-je pour renvoyer un article ?

**Extraction · 0,169 ms** — Vous disposez de 7 jours après la réception pour retourner un article qui ne vous convient pas. Il doit être renvoyé dans son emballage d'origine, non utilisé. Signalez le retour depuis la page « Mes commandes » avant de renvoyer le colis.

**Ollama · 48,53 s** — Vous disposez de 7 jours après la réception pour retourner un article qui ne vous convient pas. Ce délai s'applique uniquement si l'article est renvoyé dans son emballage d'origine et non utilisé. N'oubliez pas de signaler le retour depuis la page « Mes commandes » avant d'envoyer le colis.

**Passages proposés au modèle** — retours.md › Retourner un article · retours.md › Article abîmé à la réception · livraison.md › Délais de livraison

### 7. Quel est le délai de remboursement ?

**Extraction · 0,168 ms** — Le remboursement est effectué sous 10 jours après la réception du retour par la coopérative, sur le moyen de paiement utilisé. Pour un paiement à la livraison, le remboursement se fait par virement bancaire.

**Ollama · 33,35 s** — Le remboursement est effectué sous 10 jours après la réception du retour par la coopérative. Pour les paiements à la livraison, il se fait par virement bancaire. Ce délai s'applique sur le moyen de paiement utilisé initialement.

**Passages proposés au modèle** — retours.md › Remboursement · livraison.md › Délais de livraison

### 8. Mon tajine est arrivé cassé, que faire ?

**Extraction · 0,163 ms** — Si un article arrive cassé ou abîmé, par exemple un tajine fêlé, prenez une photo et signalez-le sous 48 heures : la coopérative le remplace sans frais.

**Ollama · 25,44 s** — Prenez une photo de votre tajine fêlé et signalez-le immédiatement. Vous devez effectuer cette démarche sous 48 heures après la réception. La coopérative vous remplace alors l'article sans frais.

**Passages proposés au modèle** — retours.md › Article abîmé à la réception

### 9. Puis-je payer en espèces à la livraison ?

**Extraction · 0,173 ms** — Vous pouvez payer par carte bancaire, par virement bancaire, par paiement mobile ou en espèces à la livraison. Le paiement à la livraison est limité aux commandes de 3 000 DH maximum.

**Ollama · 55,50 s** — Oui, vous pouvez payer en espèces à la livraison selon les modalités de paiement disponibles sur SoukConnect. Cependant, cette option est limitée aux commandes d'un montant maximum de 3 000 DH. Veuillez noter que le frais de livraison s'applique sauf si votre commande dépasse 500 DH ou concerne des produits numériques.

**Passages proposés au modèle** — paiement.md › Moyens de paiement acceptés · livraison.md › Frais de livraison · livraison.md › Livraison à l'étranger

### 10. Mon numéro de carte est-il conservé ?

**Extraction · 0,176 ms** — Le numéro de votre carte n'est jamais conservé par SoukConnect : seule la banque le traite. Seuls les quatre derniers chiffres apparaissent sur votre reçu.

**Ollama · 27,06 s** — Non, votre numéro de carte n'est jamais conservé par SoukConnect. Seule la banque traite ces informations et seuls les quatre derniers chiffres apparaissent sur votre reçu.

**Passages proposés au modèle** — paiement.md › Sécurité du paiement par carte · livraison.md › Suivi du colis

### 11. Quelle référence indiquer sur mon virement ?

**Extraction · 0,202 ms** — Après la commande, vous recevez une référence de virement au format VIR-000123. Indiquez-la dans le libellé du virement : la commande est confirmée dès réception des fonds.

**Ollama · 37,46 s** — Après la commande, vous recevez une référence de virement au format VIR-000123. Indiquez cette référence dans le libellé du virement pour confirmer votre commande dès réception des fonds.

**Passages proposés au modèle** — paiement.md › Paiement par virement

### 12. Comment utiliser un code promo ?

**Extraction · 0,171 ms** — Dans le panier, saisissez BIENVENUE pour 10 % de remise ou GRANDPANIER pour 20 % dès 500 DH d'achat. La livraison est calculée après remise. Chaque code a une date d'expiration et parfois un montant minimum d'achat. Un seul code par commande.

**Ollama · 32,92 s** — Dans le panier, saisissez BIENVENUE pour obtenir 10 % de remise ou GRANDPANIER pour 20 % dès 500 DH d'achat. La livraison est calculée après l'application de la remise et chaque code a une date d'expiration. Un seul code peut être utilisé par commande.

**Passages proposés au modèle** — paiement.md › Codes promo

### 13. Quelle commission prend la plateforme ?

**Extraction · 0,170 ms** — Le prix affiché revient à la coopérative, après une commission de plateforme de 8 %. Les artisanes et les artisans fixent eux-mêmes leurs prix.

**Ollama · 23,96 s** — La plateforme SoukConnect applique une commission de 8 % sur le prix affiché. Ce montant revient ensuite à la coopérative concernée. Les artisans et artisanes fixent eux-mêmes leurs prix avant cette prise en compte.

**Passages proposés au modèle** — cooperatives.md › Commerce équitable

### 14. Comment contacter une coopérative ?

**Extraction · 0,175 ms** — Chaque fiche produit propose un bouton « Contacter la coopérative ». Pour une question sur une commande, indiquez toujours votre numéro de commande.

**Ollama · 30,21 s** — Pour chaque produit, vous pouvez cliquer sur le bouton « Contacter la coopérative » présent sur sa fiche. Si votre question concerne une commande spécifique, n'oubliez pas d'indiquer toujours votre numéro de commande. Chaque coopérative gère elle-même ses propres contacts et stocks.

**Passages proposés au modèle** — cooperatives.md › Contacter une coopérative · cooperatives.md › Qui vend sur SoukConnect ?

### 15. Puis-je retourner une création personnalisée ?

**Extraction · 0,217 ms** — Peut-on retourner une création personnalisée ? Les produits sur mesure, comme un tapis tissé aux dimensions demandées, ne sont ni repris ni échangés. Les produits cosmétiques ouverts, comme une huile d'argan dont le flacon a été entamé, ne peuvent pas être retournés pour des raisons d'hygiène.

**Ollama · 37,48 s** — Non, les créations personnalisées ne sont ni reprises ni échangées selon notre politique. Cela s'applique également aux produits cosmétiques ouverts pour des raisons d'hygiène. Vous disposez de 7 jours pour retourner uniquement les articles non utilisés et dans leur emballage d'origine.

**Passages proposés au modèle** — retours.md › Articles qui ne peuvent pas être retournés · retours.md › Retourner un article
