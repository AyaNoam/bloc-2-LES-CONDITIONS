premier_nombre=int(input("n1:"))
deuxième_nomber=int(input("n2:"))
if premier_nombre<0 and deuxième_nomber<0:
    print("produit positif")
elif (premier_nombre<0 and deuxième_nomber >0) or ( premier_nombre >0 and deuxième_nomber<0):
    print("produit négatif")
else:
    print("null")
