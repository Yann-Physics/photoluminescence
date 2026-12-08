#pour lancer le programme:   bash main.sh "Spectre_photoluminescence(2).txt"

if [ -f "$1" ]
then
    if python3 intensite.py "$@"
    then
        python3 recherche_plot.py
    else
        echo "Erreur lors de l'execution de intensite.py"
        exit 1
    fi
else
    echo "Veuillez lancer le programme sous cette forme"
    echo "bash main.sh + fichier.txt + pas "
    echo "Le pas correspond a la largeur des fenetres en nm. entier strictement positif (10 par defaut) "
    exit 1
fi
