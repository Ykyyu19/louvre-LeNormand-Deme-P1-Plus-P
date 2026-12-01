import os
import json
import time

def verifier():
    chemin = "data/sauvegarde.json"
    if not os.path.exists(chemin):
        return False
    with open(chemin, "r", encoding="utf-8") as f:
        texte = f.read()
    if texte.strip() == "":
        return False
    with open(chemin, "r", encoding="utf-8") as f:
        contenu = json.load(f)
    for cle in ["detective", "contexte", "verite"]:
        if cle not in contenu:
            return False
        if contenu[cle] is None:
            return False
    return True

def charger():
    with open("data/sauvegarde.json", "r", encoding="utf-8") as f:
        contenu = json.load(f)
        detective = contenu["detective"]
        contexte = contenu["contexte"]
        verite = contenu["verite"]
        return detective, contexte, verite

def sauvegarder(detective, contexte, verite ):
    sauvegarde = {
        "detective": detective,
        "contexte": contexte,
        "verite": verite,
        "date": time.strftime("%d/%m/%Y %H:%M:%S")
    }
    with open("data/sauvegarde.json", "w", encoding="utf-8") as f:
        json.dump(sauvegarde, f, ensure_ascii=False, indent=4)
