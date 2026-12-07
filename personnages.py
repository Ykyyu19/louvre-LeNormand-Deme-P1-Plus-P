from utils import charger_fichier

def lire_personnage(nom_fichier):
    liste_personnages = charger_fichier(nom_fichier)
    resultat = []
    for personnage in liste_personnages:
        resultat.append(personnage["code"], personnage["nom"],personnage["role"])
    resultat=tuple(resultat)
    return resultat

VISITEURS = lire_personnage("visiteurs.json")
EMPLOYES = lire_personnage("employes.json")
CODES = {}
for personnage in VISITEURS:
    CODES [personnage[0]]=personnage[1]
for personnage in EMPLOYES:
    CODES[personnage[0]]=personnage[1]




