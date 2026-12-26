# TP8 · Relancer les démonstrations

Depuis la racine du dépôt, utiliser PowerShell avec l’environnement Python activé. Les trois serveurs sont liés à la boucle locale. Les paniers et commandes sont en mémoire. Chaque processus a son propre catalogue. Utiliser exclusivement des données fictives.

| Démonstration sur le poste | Adresse | Comportement |
|---|---|---|
| Boutique classique | [Port 8000](http://127.0.0.1:8000) | Réponse extraite de la FAQ |
| Conteneur Docker | [Port 18000](http://127.0.0.1:18000) | Catalogue isolé, FAQ extractive |
| Génération Ollama | [Port 18001](http://127.0.0.1:18001) | qwen2.5:1.5b pour la démo |

## Docker

Docker Desktop utilise WSL 2. La construction a réussi avec Python 3.15.3 slim. L’image de démonstration utilise seulement FastAPI, Uvicorn et leurs dépendances. Les outils de test et de mesure restent sur l’hôte. La taille rapportée est passée de 523 418 675 à 209 803 439 octets. Le processus tourne sous l’UID 1000. Le conteneur testé utilise une racine en lecture seule, sans capacités Linux, avec un espace temporaire en mémoire. Le contrôle de santé interroge le catalogue.

Si le conteneur existe déjà, utiliser `docker start soukconnect-m114` pour le relancer après un arrêt. Sur un autre poste, le créer ainsi.

```powershell
docker build -t soukconnect:m114 .
docker run -d --name soukconnect-m114 -p 127.0.0.1:18000:8000 --read-only --tmpfs /tmp:rw,noexec,nosuid,size=32m --cap-drop ALL --security-opt no-new-privileges soukconnect:m114
docker ps --filter name=soukconnect-m114
python -m mesures.verifier_docker
```

**Essai réel.** Le contrôle a constaté 12 produits et un schéma OpenAPI accessible. Le panier de deux huiles ARG-250 avec BIENVENUE a donné 304,82 DH. La commande fictive SC-1001 a vidé le panier et fait passer le stock de 40 à 38. L’annulation a rétabli les 40 unités. L’assistant a cité paiement.md pour les espèces. Le contrôle de dépendances du conteneur a réussi. Pour l’arrêter, utiliser `docker stop soukconnect-m114`.

## Ollama

La comparaison du 25 décembre a utilisé qwen3.5:9b. Le 26 décembre, ce modèle ne figurait plus dans `ollama list`. Pour une démonstration légère, démarrer Ollama, vérifier la liste et télécharger si nécessaire le petit modèle avec `ollama pull qwen2.5:1.5b`. Ses réponses et ses temps peuvent différer de ceux du rapport. Dans une fenêtre PowerShell dédiée, si le port 18001 est libre, lancer le serveur suivant.

```powershell
$env:SOUK_IA = "ollama"
$env:SOUK_MODELE = "qwen2.5:1.5b"
python -m uvicorn soukconnect.api:app --host 127.0.0.1 --port 18001
```

Ouvrir la boutique et poser la question « Quelle commission prend la plateforme ? ». Le contrôle HTTP avec le modèle 9B a renvoyé 8 % avec la rubrique Commerce équitable du fichier cooperatives.md. Vérifier aussi le sens de la reformulation dans le [rapport des 15 cas](mesures/ollama.md). Le délai maximal de la boutique est de 180 secondes. Si Ollama échoue, elle rend le premier passage. Le banc de mesure exige au contraire une vraie génération, avec un délai de 240 secondes par question.

Dans une seconde fenêtre, pour rejouer la comparaison sans écraser les résultats publiés, utiliser les commandes suivantes.

```powershell
ollama pull qwen3.5:9b
$env:SOUK_MODELE = "qwen3.5:9b"
python -m mesures.evaluer_assistant
python -X utf8 -m mesures.comparer_ollama
```

Le temps médian observé est de 33,35 secondes pour le modèle, contre 0,173 milliseconde pour l’extraction. Prévoir plusieurs minutes pour la série. Arrêter Uvicorn avec Ctrl+C dans son terminal. Pour retrouver les réponses extractives dans une autre session, lancer l’application sans définir SOUK_IA.
