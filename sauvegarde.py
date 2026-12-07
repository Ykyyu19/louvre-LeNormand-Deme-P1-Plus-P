import json
import time
import os

def verifier():
    chemin = "data/sauvegarde.json"
    if not os.path.exists(chemin)
        return False
    with open(chemin, "r", encoding="utf-8") as f:
        texte = f.read()
    if texte.strip() == "":
        return False
    with open(chemin, "r", encoding="utf-8") as f:
        contenue = json.load(f)
    for cle in ["detective", "contexte", "verité"]:
        if cle not in contenu:
            return False
        if contenu[cle] is None:
            return False
    return True

def charger():
    with open(chemin, "r", encoding="utf-8") as f:
        contenu = json.load(f)
        detective = contenu["detective"]
        contexte = contexte["contexte0"]
        verite = contenu["verite"]
        return detective, contexte, verite

def sauvegarder(detective, contexte, verite):
    sauvegarde = {
        "detective": detective,
        "contexte": contenu,
        "verite": verite,
        "sauvegarde_le":time.strftime("%d/%m/%Y %H:%M:%S")
    }
    with open("data/sauvegarde.json", "w", encoding="utf-8") as f:
        json.dump(sauvegarde, f, ensure_ascii=False, indent=4)

def effacer():
	sauvegarde = {
		"detective": None,
		"contexte": None,
		"verite": None,
		"sauvegarde_le": None
	}
	with open("data/sauvegarde.json", "w", encoding="utf-8") as f:
		json.dump(sauvegarde, f, ensure_ascii=False, indent=4)