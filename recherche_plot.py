mini = float(input("Longueur d'onde minimale (nm) : "))
maxi = float(input("Longueur d'onde maximale (nm) : "))

if mini > maxi:
    print("Intervalle incorrect")
    exit(1)

fichier = open("index/fenetres.txt", "r")
pas = int(fichier.readline())

for ligne in fichier:
    debut = int(ligne)

    if debut <= maxi and debut + pas > mini:
        nom = "index/" + str(debut) + ".txt"
        mesures = open(nom, "r")

        for mesure in mesures:
            valeurs = mesure.split()
            longueur = float(valeurs[0])
            intensite = float(valeurs[1])

            if mini <= longueur <= maxi:
                print(longueur, "nm :", intensite)

        mesures.close()

fichier.close()