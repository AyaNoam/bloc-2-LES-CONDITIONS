prix=float(input("prix au compteur:"))
heure=float(input("quelle heure:"))
#prix1=prix*1,5
if heure>=23 or heure<0 or prix<0:  
    print("erreur404!")
elif heure>=20 or heure<6:
    print(f"à payer : {(prix*0.5)+prix:.2f}")
else:
    print(f"à payer : {prix:.2f}dh")