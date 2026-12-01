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

def remplacer_fichier(contenu):
    fichier = open(chemin("rapport_final.txt"),"w", encoding="utf-8")
    fichier.write(contenu)
    fichier.close()

def trier(scores):
    liste = list(scores.items())
    for i in range (len(liste)):
        for j in range (i+1, len(liste)):
            if liste[j][1]>liste[i][1]:
                exchange = liste[j]
                liste[j] = liste[i]
                liste[i] = exchange
    return liste





