### Tables de multiplacations ###

#   Table de 7
def affiche_table_de_7():
    for i in range(1, 11):
        print("7 x {0} = {1}".format(i, 7*i))

#   Table de l'entier que l'utilisateur veut
def affiche_une_table(u):
    for i in range(1,11):
        print("{0} x {1} = {2}".format(i, u, i*u))

### Calcul des volumes ###    

def VCube(cote):
    v= cote**3
    print(v)

def VBoule(rayon):
    v = (4/3)*pi*rayon**3
    print("Le volume de la boule est",v)

def VCylindre(rayon,hauteur):
    aire = pi*rayon**2
    v = aire*hauteur
    print("Le  volume du cylindre est",v) 

def VPR(longueur,hauteur,largeur):
    v = longueur*hauteur*largeur
    print("Le volume du parallépide rectangle est",v)