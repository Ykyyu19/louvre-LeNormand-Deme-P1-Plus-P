def titre():
    print("                              LE MYSTERE DU LOUVRE")
    print("                       UNE ENQUÊTE POLICIÈRE INTERACTIVE")
    print("               Quatre bijoux ont disparu de la Galerie d'Apollon.")
    print("                         Saurez-vous découvrir la vérité ?")


def main():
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
