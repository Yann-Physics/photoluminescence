import sys
import os


# Recuperation et verification des arguments

nom = sys.argv[1]
# par defaut 10
pas = 10

if len(sys.argv) > 2:
    pas = int(sys.argv[2])

if pas <= 0:
    print("Le pas doit etre positif")
    sys.exit(1)


# Lecture du spectre et creation du dictionnaire

def creer_index(nom, pas):
    bibli = {}
    fichier = open(nom, "r")
    lecture = False

    for ligne in fichier:
#condition sur la boucle for (les ficher doivent etre bornés par Begin Spectral Data et End Spectral Data)

        if "Begin Spectral Data" in ligne:
            lecture = True
            continue

        if "End Spectral Data" in ligne:
            break

        valeurs = ligne.split()

        if lecture and len(valeurs) == 2:
            longueur = float(valeurs[0])  #en nm
            intensite = float(valeurs[1])

            debut = int(longueur // pas) * pas #fenêtre de longueurs d'onde

            if debut not in bibli:
                bibli[debut] = []

            bibli[debut].append((intensite, longueur))

    fichier.close() #pas obligatoir mais bon pour les ressources 
    return bibli


# Tri et affichage des statistiques

def afficher_valeurs(bibli, pas):

    for fenetre in sorted(bibli): #par ordre crossant 
        bibli[fenetre].sort()
        liste_intensite = []

        for intensite, longueur in bibli[fenetre]:
            liste_intensite.append(intensite)

        print("Fenetre :", fenetre, "-", fenetre + pas, "nm")
        print("Nombre :", len(liste_intensite))
        print("Minimum :", min(liste_intensite))
        print("Moyenne :", round(sum(liste_intensite) / len(liste_intensite), 2))
        print("Maximum :", max(liste_intensite))


# Sauvegarde de l'index pour le deuxieme script

def sauver_index(bibli, pas):

    os.makedirs("index", exist_ok=True)

    liste = open("index/fenetres.txt", "w")
    liste.write(str(pas) + "\n")

    for debut in sorted(bibli):
        liste.write(str(debut) + "\n")

        fichier = open("index/" + str(debut) + ".txt", "w")

        for intensite, longueur in bibli[debut]:
            fichier.write(str(longueur) + " " + str(intensite) + "\n")

        fichier.close()

    liste.close()


# Execution du programme

bibli = creer_index(nom, pas)
afficher_valeurs(bibli, pas)
sauver_index(bibli, pas)
