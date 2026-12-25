"""Comparer la FAQ extractive et Ollama sur les mêmes passages, en local."""

import json
import os
from pathlib import Path
from time import perf_counter

from soukconnect.assistant import SEUIL_PERTINENCE, AssistantClient, GenerateurOllama


def main():
    modele = os.getenv("SOUK_MODELE", "qwen3.5:9b")
    moteur = GenerateurOllama(modele, url="http://127.0.0.1:11434", delai_s=240)
    faq = AssistantClient.depuis_dossier(Path("donnees/faq"))
    cas = json.loads(Path("donnees/eval_assistant.json").read_text(encoding="utf-8"))
    for exemple in cas:
        question = exemple["question"]
        debut = perf_counter()
        extrait = faq.repondre(question)
        duree = (perf_counter() - debut) * 1000
        debut = perf_counter()
        passages = [
            p
            for p, score in faq.rechercher(question, moteur.nombre_passages)
            if score >= SEUIL_PERTINENCE
        ]
        if not passages:
            raise ValueError(f"Aucune source pertinente pour {question}")
        texte = moteur.generer_strict(question, passages)
        ligne = {
            **exemple,
            "modele": modele,
            "extractif_ms": round(duree, 3),
            "ollama_ms": round((perf_counter() - debut) * 1000, 1),
            "sources": [f"{p.source} › {p.titre}" for p in passages],
            "extrait": extrait.texte,
            "reponse": texte,
        }
        print(json.dumps(ligne, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
