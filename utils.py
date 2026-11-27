import json

def chemin(nom):
    nom = "data/" + nom
    return nom

def charger_fichier(nom):
    adresse = chemin(nom)
    fichier = open(adresse, "r", encoding="utf-8")
    donnees = json.load(fichier)
    fichier.close()
    return donnees

def ecrire_json(donnees, nom):
    adresse = chemin(nom)
    fichier = open(adresse, "w", encoding="utf-8")
    json.dump(donnees, fichier, ensure_ascii=False, indent=4)
    fichier.close()

def noter_au_journal (message):
    fichier = open(chemin("journal_enquete.txt"),"a", encoding="utf-8")
    fichier.write(message + "\n")
    fichier.close()

