from math import *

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
    
    
###  Calcul périmètres et aires ###
def perimetre_aire_rectangle(a,b):
    P = 2*a + 2*b
    Aire = a*b
    print("Le périmètre du rectangle est {0} et son aire est {1}".format(P, Aire))

def perimetre_aire_disque(r):
    p = pi * r * 2
    aire = pi*r**2
    print("Le périmètre du disque est {0} et son aire est {1}".format(p, aire))
    return p,aire
    
for rayon in range(0,30):
    rayona = (rayon/10)    
    p,aire = perimetre_aire_disque(rayona)
    if p < aire:
        print("Pour un rayon {0}, l'aire est supérieur au périmètre".format(rayona))

### Permet de vérifier si un produit est bon ###        
def calcul_est_exacte(a,b,reponse):
    if reponse == a*b:
        return True
    else:
        return False
    return calcul_est_exacte

#Vérification du produit en fonction de la langue
def test_m(a,b,lang):
    if lang == "français":
        c = int(input("Quelle est le produit {0} et {1} ? ".format(a,b)))
        if c == a*b:
            print("Bien joué")
        else:
            print("Ce n'est pas la bonne réponse")
    elif lang == "anglais":
        c = int(input("What is the result of multiplying {0} and {1}".format(a,b)))
        if c == a*b:
            print("Well done")
        else:
            print("It is not the correct answer")


### racine et valeur absolue ###
def valeur_absolue(x):
    if x >= 0:
        va = x
    else :
        va = x*(-1)
    return va

def racine_du_carre(x):
    rdc = sqrt(x**2)
    return rdc

#les résultats sont les mêmes donc on peut dire :
for i in range(-100,101):
    e = racine_du_carre(i)
    f = valeur_absolue(i)
    print("{0},{1}".format(e, f))
print("Ces deux fonctions sont expérimentalement égales")


### Fonction vérifiant/démontrant les identités remarquables ###

#Pour une indentité de degré 2
def F1(a,b):
    g = (a+b)**2
    return g

def F2(a,b):
    h = a**2+2*a*b+b**2
    return h

for j in range(-100,101):
    for i in range(-100,101):
        k = F1(j,i)
        l = F2(j,i)
    if l == k:
        print("Ces deux fonctions sont expérimentalement égales")

#Pour une identité de degré 3
def test_egalite(a,b):
    g = (a-b)**3 
    h = a**3-3*a**2*b+3*a*b**2-b**3
    if g == h:
        print("L'égalité est vraie")
    else:
        print("L'égalité est fausse")
