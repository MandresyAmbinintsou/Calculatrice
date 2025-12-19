def addition(a, b):
    return a + b

def soustraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        raise ValueError("Division par zéro")
    return a / b
1
def menu():
    print("=== Calculatrice Simple ===")
    print("1. Addition")
    print("2. Soustraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Quitter")

while True:
    menu()
    choix = input("Choisissez une option (1-5) : ")

    if choix == '5':
        print("Au revoir !")
        break

    a = float(input("Entrez le premier nombre : "))
    b = float(input("Entrez le deuxième nombre : "))

    if choix == '1':
        print("Résultat :", addition(a, b))
    elif choix == '2':
        print("Résultat :", soustraction(a, b))
    elif choix == '3':
        print("Résultat :", multiplication(a, b))
    elif choix == '4':
        print("Résultat :", division(a, b))
    else:
        print("Option invalide !")

    print("\n")
