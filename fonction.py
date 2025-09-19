def bonjour():
    print("Bonjour !")
def salut(nom):
    print("Salut ",nom)
def addition(a,b):
    return a + b
def soustraction(a, b):
    return a - b
def multiplication(a, b):
    return a*b
def division(a,b):
    return a // b
def carre(x):
    return x ** 2
def pair(x):
    if x % 2 == 0:
        return True
    else: return False
def maximum(a,b):
    return max(a, b)
def minimum(a,b):
    return min(a,b)
def moyenne(liste):
    i = 0
    x = 0
    for nombre in liste:
        i+=nombre
        x += 1
    return i / x
def somme(liste):
    i = 0
    for nombre in liste:
        i += nombre
    return i
def produit(liste):
    i = 1
    for nombre in liste:
        i= i*nombre
    return i