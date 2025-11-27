import time
dictionnaire = {"pomme": 0.57, "banane": 1, "poire": 0.80, "pastèque": 4.99, "cerise": 3.50}
items = list(dictionnaire.keys())
prix = list(dictionnaire.values())
nb_items = len(items)
nb_panier = 0
panier = {}
objet = ""
total = 0

def stock():
    print("\n----- STOCK -----")
    print(f"Fruits disponibles en stock : {nb_items}\n")

    for i in range(nb_items):
        fruit = items[i]
        prix_fruit = dictionnaire[fruit]
        print(f"{fruit} = {prix_fruit}€", end="  ")
    print(end="\n\n")

def affichage_panier():
    print("\n----- PANIER -----")
    print(f"Vous avez {nb_panier} produits dans votre panier: ")
    for i in range(0, len(list(panier.keys()))):
        if list(panier.values())[i] > 1:
            print(f"{list(panier.values())[i]} {list(panier.keys())[i]}s = {(dictionnaire[list(panier.keys())[i]])*(list(panier.values())[i])}€", end="  ")
        else:
            print(list(panier.values())[i], list(panier.keys())[i], end=", ")
    print("\n\n----- prix -----")
    total = 0
    for i in range(0, len(list(panier.keys()))):
        fruit = list(panier.keys())[i]
        quantite = list(panier.values())[i]
        prix_fruit = dictionnaire[fruit]
        total_fruit = prix_fruit * quantite
        total += total_fruit
    print(f"Total du panier: {round(total, 2)}€", end="\n\n")
    return total

print("\nBienvenue dans notre magasin de fruits ! (tapez help pour aide et q pour quitter)") 
stock()

while True:
    objet = input("Que voulez vous acheter ?: ")
    
    if objet.lower() == 'q':
         break
    elif objet in items:
            panier[objet] = panier.get(objet, 0) + 1
            nb_panier += 1
            print(f"{objet} ajouté au panier")
    elif objet.lower() == 'stock':
        stock()
    elif objet.lower() == 'panier':
        affichage_panier()
    elif objet.lower() == 'help':
        print("-------- commandes disponibles -------\n")
        print("stock : afficher les produits disponibles\n")
        print("panier : afficher le contenu du panier\n")
        print("help : afficher les commandes disponibles\n")
        print("q : quitter le magasin\n")
    else:
        print(f"produit {objet} non disponible, tapez 'stock' pour voir les produits disponibles")

affichage_panier()

print(f"le total pour le panier de {nb_panier} produit/s s'élève à {round(affichage_panier(), 2)}€\n")

payment = input("Voulez-vous payer (Y/N): ")

if payment.upper() == 'Y':
    
    print("processing ")
    time.sleep(1)
    print("process complete")
    time.sleep(1)
    print("Merci d'avoir commandé chez nous !")
    time.sleep(1)
else:
    print("votre commande a été annulée, à bientôt !")