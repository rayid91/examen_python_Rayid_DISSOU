nombre = 10
if nombre > 0: print("Le nombre est positif")
if nombre < 0: print("Le nombre est négatif")
if nombre == 0: print("Le nombre est nul")
if nombre % 2 == 0: print("Le nombre est pair")
else: print("Le nombre est impair")
chaine = "test"
if "a" in chaine:
    print("Le mot contient la lettre 'a")
else:
    print("Le mot ne contient pas la lettre 'a' ")
if "Python" == "python":
    print(True)
else:
    print(False)
if 5 > 3:
    print(True)
else:
    print(False)
note = 20 #svp
if note >= 10: print("Admis")  
else: print("Ajourné")
age = 17
if age > 18: print(True)
else: print (False)
motdepasse = "admin123"
if motdepasse == "admin123": print("Accès accepté")
else: print("Accès Refusé")
nombre = 98
if nombre >= 1 and nombre <= 100: print("Compris entre 1 et 100 inclus")
else: print("Non compris entre 1 et 100 inclus")
char = "e"
if char in ['a', 'e', 'i', 'o', 'u', 'y']:
    print("Voyelle")
else: print("Consonne")
multiple3 = 17
if multiple3 % 3 == 0: print("Multiple de 3")
else: print("Pas un multiple de 3")
divisiblepar7 = 35
if divisiblepar7 % 7 == 0: print("Divisible par 7")
else: print("Non divisible par 7")
positifetpair = 18
if nombre > 0 and nombre % 2 == 0: print("Le nombre est positif et pair")
else: print("Le nombre n'est pas positif et pair")
chaine2 = "test"
if chaine2 == "": print("La chaine est vide")
else: print("La chaine n'est pas vide")
note2 = 30
if note2 >= 0 and note2 <= 20: print("Compris entre 0 et 20")
else: print("Non compris entre 0 et 20")
nombre3 = 78
if nombre3 not in range(10, 51):
    print("Supérieur à 50 ou inférieur à 10")
else: print("Non supérieur à 50 ou inférieur à 10")
personne = int(input("Quelle age avez vous ?"))
if personne >= 18: print("Vous etes majeur")
else: print("Vous etes mineur")
userage = 19
usermdp = "mauvaismdp"
if userage >= 18 and usermdp == "bonmdp": print("Accès autorisé")
else: print("Accès Refusé")
note4 = 13
if note4 >= 15: print("Excellent")
elif note4 >= 10: print("Moyen")
else: print("Insuffisant")