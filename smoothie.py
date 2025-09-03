def ingredient():
    """Cette fonction permet de préparer le Smoothie selon les ingrédients choisis."""
    bananes = int(input("Veuillez saisir le nombre de bananes que vous souhaitez pour votre Smoothie : "))
    fraises = int(input("Veuillez saisir le nombre de fraises que vous souhaitez pour votre Smoothie : "))
    lait = int(input("Veuillez saisir la quantité de lait que vous souhaitez pour votre Smoothie : "))
    print(
        f"Ingredients ajoutes : {bananes} bananes, {fraises} fraises et {lait} ml de lait")

    if (lait >= 200):
        print("Le lait est suffisant.\nVotre Smoothie est pret !")
    else:
        print("Le lait est insuffisant.\nVotre Smoothie a besoin de plus de lait !")


def bonjour(prenom):
    """Cette fonction permet de saluer le client."""
    print(f'Bonjour {prenom}')
    
def menu_principal(prenom):
    """Cette fonction permet d'utiliser les fonctions précédentes en une seule fois."""
    while True :
        try :
            bonjour(prenom)
            ingredient()
        except ValueError:
            print(f"Veuillez saisir une valeur !\n")
        except Exception as e :
            print(f"Erreur inattendue : {e}")

# Le programme démarre ici.

if __name__ == '__main__':
    menu_principal('Ndeye')
