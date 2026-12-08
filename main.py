import random


def jouer():
    secret = random.randint(1, 10)
    essais_max = 3

    print("\n=== JEU DE DEVINETTE ===")
    print(f"Devine le nombre secret entre 1 et 10. Tu as {essais_max} essais !")

    for essai in range(1, essais_max + 1):
        while True:
            try:
                devine = int(input(f"\nEssai {essai}/{essais_max} - Ton nombre : "))
                if 1 <= devine <= 10:
                    break
                else:
                    print("Attention : choisis un nombre uniquement entre 1 et 10.")
            except ValueError:
                print("Erreur : merci d'entrer un nombre entier valide.")

        if devine == secret:
            print(f"Bravo ! Tu as gagné en {essai} essai(s) !")
            break
        elif devine < secret:
            print("C'est plus grand !")
        else:
            print("C'est plus petit !")
    else:
        print(f"\nDommage, tu as épuisé tes {essais_max} essais ! Le nombre était {secret}.")


def demarrer():
    while True:
        jouer()
        rejouer = input("\nVeux-tu rejouer ? (o/n) : ").strip().lower()
        if rejouer != "o":
            print("Merci d'avoir joué ! À bientôt.")
            break


if __name__ == "__main__":
    demarrer()
