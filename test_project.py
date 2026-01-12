# Il s'agit d'un script permettant de tester les différentes fonction du fichier project.py

# Importations des fonctions du fichier project.py

from project import optimisation_IV,nombre_capsule_argent,simulation_loi_PV,simulation_loi_Attaque,simulation_loi_Defense,simulation_loi_AttaqueSpe,simulation_loi_DefenseSpe,simulation_loi_Vitesse

def test_optimisation_IV():
    
    # On vérifie que la fonction optimisation_IV renvoit bien la liste optimisée où ses éléments valent tous 31
    assert optimisation_IV([4,8,17,7,15,20])==[31,31,31,31,31,31] 
    assert optimisation_IV([31,31,31,31,31,31])==[31,31,31,31,31,31]


def test_nombre_capsule_argent():

    # On vérifie que la fonction nombre_capsule_argent renvoit le nombre total de capsules d'argent nécessaire pour avoir les IVs à 31 pour chaque statistique
    assert nombre_capsule_argent([17,10,8,9,10,5])==127 # Cas "quelconque"
    assert nombre_capsule_argent([0,0,0,0,0,0])==31*6 # Cas le plus couteux possible
    assert nombre_capsule_argent([31,31,31,31,31,31])==0 # Cas le moins couteux possible

def test_simulation_loi_PV():

    # On vérifie que la fonction simulation_loi_PV renvoit bien un entier entre 0 et 5
    assert 0<=simulation_loi_PV()<=5

def test_simulation_loi_Attaque():

    # On vérifie que la fonction simulation_loi_Attaque renvoit bien un entier entre 0 et 4
    assert 0<=simulation_loi_PV()<=4

def test_simulation_loi_Defense():

    # On vérifie que la fonction simulation_loi_Defense renvoit bien un entier entre 0 et 5
    assert 0<=simulation_loi_Defense()<=5

def test_simulation_loi_AttaqueSpe():

    # On vérifie que la fonction simulation_loi_AttaqueSpe renvoit bien un entier entre 0 et 4
    assert 0<=simulation_loi_AttaqueSpe()<=4

def test_simulation_loi_DefenseSpe():

    # On vérifie que la fonction simulation_loi_DefenseSpe renvoit bien un entier entre 0 et 5
    assert 0<=simulation_loi_DefenseSpe()<=5

def test_simulation_loi_Vitesse():

    # On vérifie que la fonction simulation_loi_Vitesse renvoit bien un entier entre 0 et 6
    assert 0<=simulation_loi_AttaqueSpe()<=6

# Je pense que les fonctions du type Optimisation_EV_Statistique ne peuvent pas etre tester car ces dernières affichent des nombres aléatoires








