import random
from utils import charger_fichier, ecrire_json, noter_au_journal
from personnages import VISITEURS, EMPLOYES, CODES
from indices import choisir_indices
from sauvegarde import verifier, charger, sauvegarder
from mini_jeux import enigme_logique, mots_cles
from enquete import trouver_personne, interroger

def entrer():
    input("Appuyez sur entrer pour commencer")

def _generer_partie():
    types_affaires = ["voleur_unique", "voleur_complice", "mise_en_scene", "faux_vol"]
    type_affaire = random.choice(types_affaires)
    coupable_principal = None
    complice = None
    innocente = None
    if type_affaire != "faux_vol":
        coupable_principal = random.choice(VISITEURS)[0]
    if type_affaire == "voleur_complice":
        complice = random.choice(EMPLOYES)[0]
    if type_affaire == "mise_en_scene":
        innocente = random.choice(VISITEURS)[0]
        while innocente == coupable_principal:
            innocente = random.choice(VISITEURS)[0]
    scores_de_base = {}
    for personnage in VISITEURS:
        scores_de_base[personnage[0]] = random.randint(5, 30)
    for personnage in EMPLOYES:
        scores_de_base[personnage[0]] = random.randint(5, 30)
    objets = charger_fichier("objets_voles.json")
    vol_au_depart = 0
    for objet in objets:
        vol_au_depart = vol_au_depart + objet["valeur_estimee"]
    verite = {
        "coupable_principal": coupable_principal,
        "complice": complice,
        "type_affaire": type_affaire,
        "innocente": innocente,
        "vol_au_depart": vol_au_depart,
        "scores_de_base": scores_de_base
    }
    ecrire_json(verite, "verite_partie.json")
    return verite


def _afficher_etat(detective, verite):
    print("\n--- État de l'enquête — Chapitre " + str(detective["chapitre"]) + " ---")
    print("Score du détective : " + str(detective["score"]))
    print("Suspects identifiés (" + str(len(detective["suspects_identifies"])) + "/7) : ", end="")
    noms = []
    for code in detective["suspects_identifies"]:
        if code in CODES:
            noms.append(CODES[code])
    print(", ".join(noms))
    print("Indices trouvés (" + str(len(detective["indices_trouves"])) + "/7) : " + ", ".join(detective["indices_trouves"]))


def _relever_indice(detective, code, verite):
    disponibles = choisir_indices(verite["type_affaire"])
    if code in disponibles and code not in detective["indices_trouves"]:
        detective["indices_trouves"].append(code)
        print("[+ Indice " + code + " ajouté à votre dossier]")
        noter_au_journal("Indice découvert : " + code)


def _chapitre1(detective, contexte, verite):
    print("\n==============================================================")
    print("CHAPITRE 1 — DÉCOUVERTE DU VOL")
    print("==============================================================")
    print("Paris, 8 h 05. Une nuit froide de mars vient de s'achever.")
    print("Le téléphone sonne : le directeur du musée du Louvre est au bout du fil.")
    print("\n« Détective " + detective["nom"] + ", il faut venir immédiatement ! Cette nuit, la Galerie d'Apollon a été dérobée. Quatre pièces majeures ont disparu. »")
    objets = charger_fichier("objets_voles.json")
    print("\nListe des pièces disparues :")
    for objet in objets:
        print("  " + objet["id"] + " — " + objet["nom"] + " — vitrine " + objet["vitrine"] + ", " + objet["emplacement"] + " — " + str(objet["valeur_estimee"]) + " €")
    print("  Valeur totale estimée : " + str(verite["vol_au_depart"]) + " €")
    print("\nVous gagnez la Galerie d'Apollon : quatre vitrines vides, un sas d'alarme neutralisé, et un personnel sous le choc. L'enquête commence.")
    noter_au_journal("Chapitre 1 terminé : découverte du vol.")
    detective["chapitre"] = 2
    entrer()


def _chapitre2(detective, contexte, verite):
    print("\n==============================================================")
    print("CHAPITRE 2 — INSPECTION DE LA SCÈNE")
    print("==============================================================")
    print("La scène est bouclée, rubalises déployées. Vous examinez les vitrines :")
    print("les serrures V12, V14, V16 et V18 présentent des micro-rayures récentes,")
    print("et le système d'alarme a été neutralisé de 23 h 52 à 00 h 01.")
    _relever_indice(detective, "I01", verite)
    print("\nSeule une personne connaissant le code de maintenance a pu agir ainsi.")
    print("Le directeur vous confie les accès à la salle des caméras.")
    reussite = enigme_logique(detective)
    if reussite:
        print("La salle des caméras est ouverte avec le code.")
    else:
        print("La porte est forcée. Vous accédez tout de même aux images.")
    print("Les images sont copiées ; leur analyse sera disponible plus tard.")
    noter_au_journal("Chapitre 2 terminé : scène inspectée et salle des caméras accessible.")
    detective["chapitre"] = 3
    entrer()


def _chapitre3(detective, contexte, verite):
    print("\n==============================================================")
    print("CHAPITRE 3 — INTERROGATOIRES")
    print("==============================================================")
    print("Visiteurs présents au musée :")
    for personnage in VISITEURS:
        print("  " + personnage[0] + " — " + personnage[1] + " (" + personnage[2] + ")")
    print("\nEmployés de service :")
    for personnage in EMPLOYES:
        print("  " + personnage[0] + " — " + personnage[1] + " (" + personnage[2] + ")")
    print("\nTapez un code pour interroger une personne, 'aide' pour rappeler les codes, ou 'suite' pour continuer.")
    while True:
        code = input("Code : ").strip().upper()
        if code == "SUITE":
            break
        elif code == "AIDE":
            print("Visiteurs : V01 à V07. Employés : E01 à E05.")
        else:
            categorie, nom, role = trouver_personne(code)
            if categorie is None:
                print("Code inconnu. Saisissez un code valide, 'aide' ou 'suite'.")
            else:
                interroger(detective, code, verite, contexte)
    print("\nAvant de quitter le musée, un gardien vous remet le registre de nuit retrouvé sur une clé USB.")
    _relever_indice(detective, "I03", verite)
    reussite = mots_cles(detective)
    if reussite:
        _relever_indice(detective, "I04", verite)
    else:
        print("Le registre reste inexploitable.")
    _relever_indice(detective, "I05", verite)
    noter_au_journal("Chapitre 3 terminé : interrogatoires effectués.")
    detective["chapitre"] = 4
    entrer()


def debuter_enquete(detective):
    if verifier():
        choix = input("Une enquête sauvegardée existe. Voulez-vous la reprendre ? (oui/non) : ").strip().lower()
        if choix == "oui":
            detective, contexte, verite = charger()
            print("Bienvenue à nouveau, " + detective["nom"] + ".")
            _afficher_etat(detective, verite)
        else:
            verite = _generer_partie()
            contexte = {"interroges": []}
    else:
        verite = _generer_partie()
        contexte = {"interroges": []}
    while detective["chapitre"] <= 3:
        if detective["chapitre"] == 1:
            _chapitre1(detective, contexte, verite)
            sauvegarder(detective, contexte, verite)
        elif detective["chapitre"] == 2:
            _chapitre2(detective, contexte, verite)
            sauvegarder(detective, contexte, verite)
        elif detective["chapitre"] == 3:
            _chapitre3(detective, contexte, verite)
            sauvegarder(detective, contexte, verite)
    print("\nLes étapes 1 à 3 de l'enquête sont terminées.")
    print("Votre progression est sauvegardée pour la suite du projet.")