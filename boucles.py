for i in range(1,11):
    print(i)
for i in range(10, 0, -1):
    print(i)
for i in range(0, 21, 2):
    print(i)
for i in range(1, 21, 2):
    print(i)
somme = 0
for i in range (1, 11):
    somme += i
print(somme)
produit = 1
for i in range(1, 6):
    produit = produit*i
print(produit)
for letter in "Python":
    print(letter)
chaine = input("chaine ?")
for char in chaine:
    print(char)
liste = [1, 2, 3]
for i in liste:
    print(i)
compteur = 0
for i in liste:
    compteur += 1
print(compteur)
for i  in range(0, 11):
    print(5*i)
multiplication = int(input("nombre ?"))
for i  in range(0, 11):
    print(multiplication*i)
voyelle = 0
for char in chaine:
    if char in ['a', 'e', 'i', 'o', 'u', 'y']:
        voyelle += 1
print (voyelle)
sommepair= 0
for i in range(0, 101, 2):
    sommepair += i
print(sommepair)
sommeimpair = 0
for i in range(1, 101, 2):
    sommeimpair += i
print(sommeimpair)
a = 1
while a < 11:
    print(a)
    a+=1
b = 10
while b > 0:
    print(b)
    b += -1
mdp = input("mot de passe")
while mdp != "bonmdp":
    mdp = mdp = input("veuillez réessayez")
for i in range(1,6):
    print("*"*i)
#je fais pas le reste je prefere commencer les fonctions
