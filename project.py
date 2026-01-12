from random import random

# But du Projet : Indiquer à l'utilisateur comment optimiser au mieux les statistiques d'un pokemon tout juste capturé.
# On s'interessera aux pokemons du jeu "Légendes Pokemon ZA" (2025).

# Chaque pokemon possède les 6 statistiques suivantes : PV, Attaque, Défense, Attaque Spéciale, Défense Spéciale, Vitesse.

# Chaque pokemon possède une nature où chaque nature augmente une statistique de 10 % et diminue une autre de 10 %. 
# Souvent le pokemon ne possède pas la nature souhaité. Il existe des objets appélés "aromates" permettant de changer la nature des pokemons. 
# Avant l'optimisation des statistiques du pokemon capturé, on supposera que le changement de nature (si besoin) du pokemon a été effectué. 

# Les IV d'un pokemon tout juste capturé sont des valeurs associées à chaque statistique et sont comprises entre 0 et 31 de manière aléatoire. 
# Les IV indiquent ainsi si un pokemon est naturellement doué ou pas. Par exemple un Salamèche avec 2 IV en attaque sera moins fort physiquement (attaque moins forte) que la plupart des autres salamèches. 

# Ainsi, la première étape de l'optimisation est d'assurer d'avoir 31 IV pour chaque statistique. 
# Dans le jeu "Légendes Pokemon ZA", les capsules d'argent permettent d'augmenter les IV des pokemons. Pour simplifier les calculs, on supposera qu'une capsule d'argent permet d'augmenter de 1 l'IV considéré.


# Programme principal

def main():

    liste_IV_pokemon=[]

    # L'utilisateur informe sur le nom du pokemon et la valeur des IVs qui doivent etre des entiers entre 0 et 31

    nom_pokemon=input("Entrer le nom du pokemon ")
    while True:
        try:
            IV_PV=int(input("Entrer la valeur de l'IV associée à la statistique PV "))
            if IV_PV>31:
                IV_PV=int(input("Entrer la valeur de l'IV associée à la statistique PV "))
            IV_Atq=int(input("Entrer la valeur de l'IV associée à la statistique Attaque "))
            if IV_Atq>31:
                IV_Atq=int(input("Entrer la valeur de l'IV associée à la statistique Attaque "))
            IV_Def=int(input("Entrer la valeur de l'IV associée à la statistique Défense "))
            if IV_Def>31:
                IV_Def=int(input("Entrer la valeur de l'IV associée à la statistique Défense "))
            IV_AtqSpé=int(input("Entrer la valeur de l'IV associée à la statistique Attaque Spé "))
            if IV_AtqSpé>31:
                IV_AtqSpé=int(input("Entrer la valeur de l'IV associée à la statistique Attaque Spé "))
            IV_DefSpé=int(input("Entrer la valeur de l'IV associée à la statistique Défense Spé "))
            if IV_DefSpé>31:
                IV_DefSpé=int(input("Entrer la valeur de l'IV associée à la statistique Défense Spé "))
            IV_Vitesse=int(input("Entrer la valeur de l'IV associée à la statistique Vitesse "))
            if IV_Vitesse>31:
                IV_Vitesse=int(input("Entrer la valeur de l'IV associée à la statistique Vitesse "))

        # Cas où l'utilisateur ne rentre pas des nombres entiers pour un des IVs
        except ValueError:
            pass

        else:
            liste_IV_pokemon.append(IV_PV)
            liste_IV_pokemon.append(IV_Atq)
            liste_IV_pokemon.append(IV_Def)
            liste_IV_pokemon.append(IV_AtqSpé)
            liste_IV_pokemon.append(IV_DefSpé)
            liste_IV_pokemon.append(IV_Vitesse)
            break

    # Affichage des IVs du pokemon sous forme d'un dictionnaire avant optimisation

    IV_Pokemon={"PV":IV_PV,
                "Attaque":IV_Atq,
                "Défense":IV_Def,
                "Attaque Spéciale":IV_AtqSpé,
                "Défense Spéciale":IV_DefSpé,
                "Vitesse":IV_Vitesse}
    print("Ivs du pokemon",nom_pokemon,"avant optimisation:",IV_Pokemon)
    

    # Affichage des IVs du pokemon sous forme d'un dictionnaire après optimisation

    liste_IV_pokemon_optimisée=optimisation_IV(liste_IV_pokemon)
    IV_pokemon_optimisée={"PV":liste_IV_pokemon_optimisée[0],
                          "Attaque":liste_IV_pokemon_optimisée[1],
                          "Défense":liste_IV_pokemon_optimisée[2],
                          "Attaque Spéciale":liste_IV_pokemon_optimisée[3],
                          "Défense Spéciale":liste_IV_pokemon_optimisée[4],
                          "Vitesse":liste_IV_pokemon_optimisée[5]}
    print("Ivs du pokemon",nom_pokemon,"après optimisation:",IV_pokemon_optimisée)


    # Infos sur le nombre de capsules d'argent dépensé pour l'optimisation des Ivs du pokemon

    print("L'optimisation des Ivs du pokemon", nom_pokemon,"a nécessité d'acheter",nombre_capsule_argent(liste_IV_pokemon),"capsules d'argent")

    # Seconde étape : Optimisation en EVs dans les statistiques privilégiés en affrontant des pokemons

    liste_statistiques=["PV","ATQ","DEF","ATQ SPE","DEF SPE","VIT"]

    strat_priv_1=input("quelle est la première statistique entre PV, ATQ, DEF, ATQ SPE, DEF SPE, VIT où on souhaite obtenir 252 EVs ")
    ## Demandez à l'utilisateur d'écrire correctement la statistique qu'il souhaite optimiser
    while strat_priv_1 not in liste_statistiques:
        strat_priv_1=input("quelle est la première statistique entre PV, ATQ, DEF, ATQ SPE, DEF SPE, VIT où on souhaite obtenir 252 EVs ")

    if strat_priv_1=="PV":
        Optimisation_EV_PV()
    elif strat_priv_1=="ATQ":
        Optimisation_EV_Attaque()
    elif strat_priv_1=="DEF":
        Optimisation_EV_Defense()
    elif strat_priv_1=="ATQ SPE":
        Optimisation_EV_AttaqueSpe()
    elif strat_priv_1=="DEF SPE":
        Optimisation_EV_DefenseSpe()
    elif strat_priv_1=="VIT":
        Optimisation_EV_Vitesse()

    strat_priv_2=input("quelle est la seconde statistique entre PV, ATQ, DEF, ATQ SPE, DEF SPE, VIT où on souhaite obtenir 252 EVs ")
    ## Demandez à l'utilisateur d'écrire correctement la statistique qu'il souhaite optimiser
    while strat_priv_2 not in liste_statistiques:
        strat_priv_2=input("quelle est la seconde statistique entre PV, ATQ, DEF, ATQ SPE, DEF SPE, VIT où on souhaite obtenir 252 EVs ")

    if strat_priv_2=="PV":
        Optimisation_EV_PV()
    elif strat_priv_2=="ATQ":
        Optimisation_EV_Attaque()
    elif strat_priv_2=="DEF":
        Optimisation_EV_Defense()
    elif strat_priv_2=="ATQ SPE":
        Optimisation_EV_AttaqueSpe()
    elif strat_priv_2=="DEF SPE":
        Optimisation_EV_DefenseSpe()
    elif strat_priv_2=="VIT":
        Optimisation_EV_Vitesse()
    
    strat_priv_3=input("quelle est la statistique entre PV, ATQ, DEF, ATQ SPE, DEF SPE, VIT où on souhaite donner les 6 EVs restants ")
    ## Demandez à l'utilisateur d'écrire correctement la statistique qu'il souhaite optimiser
    while strat_priv_3 not in liste_statistiques:
        strat_priv_3=input("quelle est la statistique entre PV, ATQ, DEF, ATQ SPE, DEF SPE, VIT où on souhaite donner les 6 EVs restants ")

    if strat_priv_3=="PV":
        Optimisation_EV_PV(6)
    elif strat_priv_3=="ATQ":
        Optimisation_EV_Attaque(6)
    elif strat_priv_3=="DEF":
        Optimisation_EV_Defense(6)
    elif strat_priv_3=="ATQ SPE":
        Optimisation_EV_AttaqueSpe(6)
    elif strat_priv_3=="DEF SPE":
        Optimisation_EV_DefenseSpe(6)
    elif strat_priv_3=="VIT":
        Optimisation_EV_Vitesse(6)
    

# Première étape de l'optimisation : Fonction permettant de retourner la liste des IV optimisés d'un pokemon capturé

def optimisation_IV(liste_IV):

    #liste_IV : Liste où figure les IV de chaque statistique du pokemon avant optimisation

    new_liste_IV=liste_IV.copy() 


    # On augmente à 31 chaque IV

    for i in range(len(new_liste_IV)):
        while new_liste_IV[i]<31:
            new_liste_IV[i]=new_liste_IV[i]+1
        
           
    return new_liste_IV


#Fonction permettant de retourner le nombre de capsules d'argent dépensé lors de l'optimisation en IV

def nombre_capsule_argent(liste_IV):

    s=0

    for i in range(len(liste_IV)):
        s=s+(31-liste_IV[i])

    return s

# D'autre part les EVs, associés chacun à une statistique, sont des grandeurs permettant d'améliorer ces dernières.
# Au moment de la capture du pokemon, celui-ci possède 0 EV dans chaque statistique. 
# Chaque pokemon peut obtenir jusqu'à 252 points EV dans une statistique, et 510 points EV au total. 
# La seconde étape de l'optimisation consiste donc à obtenir 252 points EV dans les deux stats privilégiées du pokemon et donner les 6 points EV restants dans la troisième stats privilégiée.
# Chaque pokemon, selon son espèce, donne après combat 1 à 3 points d'EV dans une statistique précise.
# Dans le jeu "Légendes Pokemon ZA" selon la stat qu'on souhaite optimiser il faudra affronter certains pokemons donneurs d'EV selon les conditions suivantes:
## PV : lieu --> Zone sauvage 19, météo --> Nuit, pokemons à affonter avec gain d'Evs et probabilités d'apparition associées: Kangourex (2,21.4%), Nanméouie (2,14.3%), Melofée (2,7.1%).
## Attaque : lieu --> Zone sauvage 13, météo --> Nuit, pokemons à affonter avec gain d'Evs et d'apparition associés: Insécateur (1,20%), Scarabrute (2,20%), Scarhino (2,20%), Brocélôme (1,20%), Desséliande (2,20%).
## Défense : lieu --> Zone sauvage 14, météo --> Nuit, pokemons à affonter avec gain d'Evs et taux d'apparition associées: Galekid (1,21.7%), Galegon (2,11.7%), Onix (1,12%).
## Attaque spéciale : lieu --> Zone sauvage 17, météo --> Nuit et pluie, pokemons avec gain d'Evs et taux d'apparition associées : Némélios (2,25%), Mélancolux (2,25%).
## Défense spéciale : lieu --> Zone sauvage 18, météo --> Jour, pokemons à affonter avec gain d'Evs et taux d'apparition associées: Tylton (1,16.7%), Altaria (2,16.7%).
## Vitesse : lieu --> Zone sauvage 1, météo --> Jour ou Nuit, pokemons à affonter avec gain d'Evs et taux d'apparition associées: Aspicot (1,14.2%), Roucool (1,21.3%), Passerouge (1,21.3%), Sapereau (1,14.2%), Pichu (1,7.1%).
    

# Fonction permettant de simuler une variable discrète qui suit la loi d'apparition de la zone sauvage 19 durant la nuit 

def simulation_loi_PV():

    t=random()
    x=5 # Mélo a une proba de 0.0714 d'apparaitre, il est assimilé à x=5
    if t <=0.2143 : # Kangourex a une proba de 0.2143 d'apparaitre , il est assimilé à x=0
        x=0
    elif t <=0.2143+0.1429 : # Nanméouie a une proba de 0.1429 d'apparaitre , il est assimilé à x=1
        x=1
    elif t <=0.2143+0.1429+0.0714 : # Mélofée a une proba de 0.0714 d'apparaitre , il est assimilé à x=2
        x=2
    elif t <=0.2143+0.1429+0.0714+0.4285 : # Couafarel a une proba de 0.4285 d'apparaitre , il est assimilé à x=3
        x=3
    elif t <=0.2143+0.1429+0.0714+0.4285+0.0714: # Evoli a une proba de 0.0714 d'apparaitre , il est assimilé à x=4
        x=4
    return x 

# Fonction permettant de mettre à 252 les EVs en PV du pokémon et d'afficher la méthode effectuée pour cela

def Optimisation_EV_PV(obj_EV=252):

    EV_PV=0
    compteur_Kangourex=0
    compteur_Nanmeouie=0
    compteur_Melofee=0

    while EV_PV<obj_EV:
        x=simulation_loi_PV()
        #On rajoute 2 EV en PV pour chaque Kangourex rencontré et on compte le nombre total de Kangourex rencontré
        if x==0:
            EV_PV=EV_PV+2
            compteur_Kangourex+=1
        #On rajoute 2 EV en PV pour chaque Nanmeouie rencontré et on compte le nombre total de Nanmeouie rencontré
        elif x==1:
            EV_PV=EV_PV+2
            compteur_Nanmeouie+=1
        #On rajoute 2 EV en PV pour chaque Mélofée rencontré et on compte le nombre total de Mélofée rencontré
        elif x==2:
            EV_PV=EV_PV+2
            compteur_Melofee+=1
        else:
            pass

    print("Le nombre d'EV en PV vaut désormais",EV_PV,"comme voulu","en ayant affronté durant la nuit en zone sauvage n°19 ",compteur_Kangourex,"Kangourex, ",compteur_Nanmeouie,"Nanmeouie et",compteur_Melofee,"Melofee")

# Fonction permettant de simuler une variable discrète qui suit la loi d'apparition de la zone sauvage 13 durant la nuit 

def simulation_loi_Attaque():

    t=random()
    x=4 # Desséliande a une proba de 0.2 d'apparaitre, il est assimilé à x=4
    if t <=0.2 : # Insécateur a une proba de 0.2 d'apparaitre , il est assimilé à x=0
        x=0
    elif t <=0.2+0.2 : # Scarabrute a une proba de 0.2 d'apparaitre , il est assimilé à x=1
        x=1
    elif t <=0.2+0.2+0.2 : # Scarhino a une proba de 0.2 d'apparaitre , il est assimilé à x=2
        x=2
    elif t <=0.2+0.2+0.2+0.2 : # Brocelome a une proba de 0.2 d'apparaitre , il est assimilé à x=3
        x=3
    return x 

# Fonction permettant de mettre à 252 les EVs en Atq du pokémon et d'afficher la méthode effectuée pour cela

def Optimisation_EV_Attaque(obj_EV=252):

    EV_Attaque=0
    compteur_Insecateur=0
    compteur_Scarabrute=0
    compteur_Scarhino=0
    compteur_Brocelome=0
    compteur_Desseliande=0

    while EV_Attaque<obj_EV:
        x=simulation_loi_Attaque()
        #On rajoute 1 EV en Attaque pour chaque Insécateur rencontré et on compte le nombre total de Insécateur rencontré
        if x==0:
            EV_Attaque+=1
            compteur_Insecateur+=1
        #On rajoute 2 EV en Atq pour chaque Scarabrute rencontré et on compte le nombre total de Scarabrute rencontré
        elif x==1:
            EV_Attaque+=2
            compteur_Scarabrute+=1
        #On rajoute 2 EV en Atq à chaque Scarhino rencontré et on compte le nombre total de Scarhino rencontré
        elif x==2:
            EV_Attaque=EV_Attaque+2
            compteur_Scarhino+=1
        #On rajoute 1 EV en Atq à chaque Brocelome rencontré et on compte le nombre total de Brocelome rencontré
        elif x==3:
            EV_Attaque=EV_Attaque+1
            compteur_Brocelome+=1
        #On rajoute 2 EV en Atq à chaque Desseliande rencontré et on compte le nombre total de Desseliande rencontré
        else:
            EV_Attaque=EV_Attaque+2
            compteur_Desseliande+=1
        

    print("Le nombre d'EV en Attaque vaut désormais",EV_Attaque,"comme voulu","en ayant affronté durant la nuit en zone sauvage n°13 ",compteur_Insecateur,"Insecateur, ",compteur_Scarabrute,"Scarabrute, ",compteur_Scarhino,"Scarhino, ",compteur_Brocelome,"Brocelome et",compteur_Desseliande,"Desseliande")

# Fonction permettant de simuler une variable discrète qui suit la loi d'apparition de la zone sauvage 14 durant la nuit 

def simulation_loi_Defense():

    t=random()
    x=5 # Rototaupe a une proba de 0.28 d'apparaitre, il est assimilé à x=5
    if t <=0.2167 : # Galekid a une proba de 0.2167 d'apparaitre , il est assimilé à x=0
        x=0
    elif t <=0.2167+0.1167 : # Galegon a une proba de 0.1167 d'apparaitre , il est assimilé à x=1
        x=1
    elif t <=0.2167+0.1167+0.12 : # Onix a une proba de 0.12 d'apparaitre , il est assimilé à x=2
        x=2
    elif t <=0.2167+0.1167+0.12+0.1333 : # Minotaupe a une proba de 0.1333 d'apparaitre , il est assimilé à x=3
        x=3
    elif t <=0.2167+0.1167+0.12+0.1333+0.1333 : # Emolga a une proba de 0.1333 d'apparaitre , il est assimilé à x=4
        x=4
    return x 

# Fonction permettant de mettre à 252 les EVs en Def du pokémon et d'afficher la méthode effectuée pour cela

def Optimisation_EV_Defense(obj_EV=252):

    EV_Defense=0
    compteur_Galekid=0
    compteur_Galegon=0
    compteur_Onix=0

    while EV_Defense<obj_EV:
        x=simulation_loi_Defense()
        #On rajoute 1 EV en Defense pour chaque Galekid rencontré et on compte le nombre total de Galekid rencontré
        if x==0:
            EV_Defense+=1
            compteur_Galekid+=1
        #On rajoute 2 EV en Defense pour chaque Galegon rencontré et on compte le nombre total de Galegon rencontré
        elif x==1:
            EV_Defense+=2
            compteur_Galegon+=1
        #On rajoute 1 EV en Def à chaque Onix rencontré et on compte le nombre total de Onix rencontré
        elif x==2:
            EV_Defense=EV_Defense+1
            compteur_Onix+=1
        else:
            pass
        

    print("Le nombre d'EV en Def vaut désormais",EV_Defense,"comme voulu","en ayant affronté durant la nuit en zone sauvage n°14 ",compteur_Galekid,"Galekid, ",compteur_Galegon,"Galegon et ",compteur_Onix,"Onix")

# Fonction permettant de simuler une variable discrète qui suit la loi d'apparition de la zone sauvage 17 durant la nuit en période de pluie

def simulation_loi_AttaqueSpe():

    t=random()
    x=4 # Mysdibule a une proba de 0.125 d'apparaitre, il est assimilé à x=4
    if t <=0.25 : # Nemelios a une proba de 0.25 d'apparaitre , il est assimilé à x=0
        x=0
    elif t <=0.25+0.25 : # Melancolux a une proba de 0.25 d'apparaitre , il est assimilé à x=1
        x=1
    elif t <=0.25+0.25+0.3375 : # Excavarenne a une proba de 0.3375 d'apparaitre , il est assimilé à x=2
        x=2
    elif t <=0.25+0.25+0.3375+0.0375 : # Marisson a une proba de 0.0375 d'apparaitre , il est assimilé à x=3
        x=3
    return x 

# Fonction permettant de mettre à 252 les EVs en Atq Spé du pokémon et d'afficher la méthode effectuée pour cela

def Optimisation_EV_AttaqueSpe(obj_EV=252):

    EV_AtqSpe=0
    compteur_Nemelios=0
    compteur_Melancolux=0

    while EV_AtqSpe<obj_EV:
        x=simulation_loi_AttaqueSpe()
        #On rajoute 2 EV en Atq Spe pour chaque Nemelios rencontré et on compte le nombre total de Nemelios rencontré
        if x==0:
            EV_AtqSpe+=2
            compteur_Nemelios+=1
        #On rajoute 2 EV en Atq Spe pour chaque Melancolux rencontré et on compte le nombre total de Melancolux rencontré
        elif x==1:
            EV_AtqSpe+=2
            compteur_Melancolux+=1
        else:
            pass

    print("Le nombre d'EV en attaque spéciale vaut",EV_AtqSpe,"comme souhaité en ayant affronté dans la zone n°17 durant une nuit pluvieuse",compteur_Nemelios,"Nemelios et",compteur_Melancolux,"Melancolux")

# Fonction permettant de simuler une variable discrète qui suit la loi d'apparition de la zone sauvage 18 durant le jour

def simulation_loi_DefenseSpe():

    t=random()
    x=5 # Feunnec a une proba de 0.1667 d'apparaitre, il est assimilé à x=5
    if t <=0.1667 : # Tylton a une proba de 0.1667 d'apparaitre , il est assimilé à x=0
        x=0
    elif t <=0.1667+0.1667 : # Altaria a une proba de 0.1667 d'apparaitre , il est assimilé à x=1
        x=1
    elif t <=0.1667+0.1667+0.1667 : # Draby a une proba de 0.1667 d'apparaitre , il est assimilé à x=2
        x=2
    elif t <=0.1667+0.1667+0.1667+0.1667 : # Drattak a une proba de 0.1667 d'apparaitre , il est assimilé à x=3
        x=3
    elif t <=0.1667+0.1667+0.1667+0.1667+0.1667 : # Lockpin a une proba de 0.1667 d'apparaitre , il est assimilé à x=4
        x=4
    return x 

# Fonction permettant de mettre à 252 les EVs en Def Spé du pokémon et d'afficher la méthode effectuée pour cela

def Optimisation_EV_DefenseSpe(obj_EV=252):

    EV_DefSpe=0
    compteur_Tylton=0
    compteur_Altaria=0

    while EV_DefSpe<obj_EV:
        x=simulation_loi_DefenseSpe()
        #On rajoute 1 EV en Def Spe pour chaque Tylton rencontré et on compte le nombre total de Tylton rencontré
        if x==0:
            EV_DefSpe+=1
            compteur_Tylton+=1
        #On rajoute 2 EV en Def Spe pour chaque Altaria rencontré et on compte le nombre total de Altaria rencontré
        elif x==1:
            EV_DefSpe+=2
            compteur_Altaria+=1
        else:
            pass
        
        

    print("Le nombre d'EV en Def Spe vaut désormais",EV_DefSpe,"comme voulu","en ayant affronté durant la journée en zone sauvage n°18 ",compteur_Tylton,"Tylton et ",compteur_Altaria,"Altaria")

# Fonction permettant de simuler une variable discrète qui suit la loi d'apparition de la zone sauvage 1 

def simulation_loi_Vitesse():

    t=random()
    x=6 # Lepidonille a une proba de 0.1418 d'apparaitre, il est assimilé à x=6
    if t <=0.1418 : # Aspicot a une proba de 0.1418 d'apparaitre , il est assimilé à x=0
        x=0
    elif t <=0.1418+0.2128 : # Roucool a une proba de 0.2128 d'apparaitre , il est assimilé à x=1
        x=1
    elif t <=0.1418+0.2128+0.2128 : # Passerouge a une proba de 0.2128 d'apparaitre , il est assimilé à x=2
        x=2
    elif t <=0.1418+0.2128+0.2128+0.1418 : # Sapereau a une proba de 0.1418 d'apparaitre , il est assimilé à x=3
        x=3
    elif t <=0.1418+0.2128+0.2128+0.1418+0.0709 : # Pichu a une proba de 0.0709 d'apparaitre , il est assimilé à x=4
        x=4
    elif t <=0.1418+0.2128+0.2128+0.1418+0.0709+0.078: # Wattouat a une proba de 0.078 d'apparaitre , il est assimilé à x=5
        x=5
    return x 

# Fonction permettant de mettre à 252 les EVs en Vit du pokémon et d'afficher la méthode effectuée pour cela

def Optimisation_EV_Vitesse(obj_EV=252):

    EV_Vit=0
    compteur_Aspicot=0
    compteur_Roucool=0
    compteur_Passerouge=0
    compteur_Sapereau=0
    compteur_Pichu=0

    while EV_Vit<obj_EV:
        x=simulation_loi_Vitesse()
        #On rajoute 1 EV en Vit pour chaque Aspicot rencontré et on compte le nombre total de Aspicot rencontré
        if x==0:
            EV_Vit+=1
            compteur_Aspicot+=1
        #On rajoute 1 EV en Vit pour chaque Roucool rencontré et on compte le nombre total de Roucool rencontré
        elif x==1:
            EV_Vit+=1
            compteur_Roucool+=1
        #On rajoute 1 EV en Vit pour chaque Passerouge rencontré et on compte le nombre total de Passerouge rencontré
        elif x==2:
            EV_Vit+=1
            compteur_Passerouge+=1
        #On rajoute 1 EV en Vit pour chaque Sapereau rencontré et on compte le nombre total de Sapereau rencontré
        elif x==3:
            EV_Vit+=1
            compteur_Sapereau+=1
        #On rajoute 1 EV en Vit pour chaque Pichu rencontré et on compte le nombre total de Pichu rencontré
        elif x==4:
            EV_Vit+=1
            compteur_Pichu+=1
        else:
            pass
        
        

    print("Le nombre d'EV en Vitesse vaut désormais",EV_Vit,"comme voulu","en ayant affronté en zone sauvage n°1 ",compteur_Aspicot,"Aspicot, ",compteur_Roucool,"Roucool, ",compteur_Passerouge,"Passerouge, ",compteur_Sapereau,"Sapereau et",compteur_Pichu,"Pichu")





if __name__ == "__main__": 
    main()

    

