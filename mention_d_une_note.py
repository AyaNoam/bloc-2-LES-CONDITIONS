note=float(input("your note:"))
if note<0 or note>20:
    print("note invalide")
elif note<10:
    print("non admis")
elif note>=16 :
    print("très bien")
elif note>=14:
    print("bien")
else:
    print("passable")
