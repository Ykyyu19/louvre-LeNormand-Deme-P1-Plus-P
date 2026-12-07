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




