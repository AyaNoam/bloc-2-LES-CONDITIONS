prix=int(input("prix au compteur:"))
heure=int(input("quelle heure:"))
#prix1=prix*1,5
if heure>=23 or heure<0 or prix<0:  
    print("erreur404!")
elif heure>=20 or heure<6:
    print((prix*0.5)+prix)
else:
    print(prix)