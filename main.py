import time
from jeu import debuter_enquete

def titre():
    print("                              LE MYSTERE DU LOUVRE")
    time.sleep(1)
    print("                       UNE ENQUÊTE POLICIÈRE INTERACTIVE")
    time.sleep(1)
    print("               Quatre bijoux ont disparu de la Galerie d'Apollon.")
    time.sleep(1)
    print("                         Saurez-vous découvrir la vérité ?")


def main():
    titre()
    nom_saisi = input("Saisir votre nom : ")
    while nom_saisi == "":
        nom_saisi = input("Saisir votre nom : ")
    detective = {
        "nom": nom_saisi,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }
    print("Bienvenue, détective " + nom_saisi + ". Votre enquête commence maintenant.")
    debuter_enquete(detective)

if __name__ == "__main__":
    main()