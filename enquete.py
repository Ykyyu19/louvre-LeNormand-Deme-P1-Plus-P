import random
from utils import charger_fichier
from personnages import VISITEURS, EMPLOYES


def trouver_personne(code):
    for personnage in VISITEURS:
        if personnage[0] == code:
            return "visiteur", personnage[1], personnage[2]
    for personnage in EMPLOYES:
        if personnage[0] == code:
            return "employe", personnage[1], personnage[2]
    return None, None, None


def interroger(detective, code, verite, contexte):
    categorie, nom, role = trouver_personne(code)
    if categorie is None:
        print("Ce code ne correspond à aucun personnage.")
        return
    temoignages = charger_fichier("temoignages.json")
    temoignage_personne = {}
    for temoignage in temoignages:
        if temoignage["code"] == code:
            temoignage_personne = temoignage
    implique = code == verite["coupable_principal"] or code == verite["complice"]
    if implique:
        branche = "coupable"
        attitude = "nerveux et évasif"
    else:
        branche = "innocent"
        attitude = "calme et répond avec précision"
    if random.randint(1, 10) <= 3:
        if attitude == "nerveux et évasif":
            attitude = "calme et répond avec précision"
        else:
            attitude = "nerveux et évasif"
    declaration = random.choice(temoignage_personne[branche])
    print("\nVous interrogez " + nom + ", " + role + ".")
    print("  " + nom + " déclare : « " + declaration + " »")
    print("  (Micro-attitude : le témoin est " + attitude + ".)")
    if "interroges" not in contexte:
        contexte["interroges"] = []
    if code not in contexte["interroges"]:
        contexte["interroges"].append(code)
        detective["score"] = detective["score"] + 5
    if categorie == "visiteur" and code not in detective["suspects_identifies"]:
        detective["suspects_identifies"].append(code)
