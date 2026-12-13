

### Tables de multiplacations ###

#   Table de 7
def affiche_table_de_7():
    for i in range(1, 11):
        print("7 x {0} = {1}".format(i, 7*i))

#   Table de l'entier que l'utilisateur veut
def affiche_une_table(u):
    for i in range(1,11):
        print("{0} x {1} = {2}".format(i, u, i*u))
