import random
from personnages import VISITEURS, EMPLOYES

def entrer():
    input("Appuyez sur entrer pour commencer")

def _generer_partie():
    types_affaires = ["voleur_unique","voleur_complice","mise_en_scene","faux_vol"]
    type_affaire = random.choice(types_affaires)
    if type_affaire == "faux_vol":
        coupable_principal = None
        complice = None
        innocente = None
    elif type_affaire == "voleur_complice":
        coupable_principal = random.choice(VISITEURS)[0]
        complice = random.choice(EMPLOYES)[0]
        innocente = None
    elif type_affaire == "mise_en_scene":
        innocente = random.choice(VISITEURS)[0]
        coupable_principal = random.choice(VISITEURS)[0]
        while innocente == coupable_principal:
            innocente = random.choice(VISITEURS)[O]
        complice = None
    else:
        coupable_principal = random.choice(VISITEURS)[0]
        complice = None
        innocente = None
    scores_de_base = {}
