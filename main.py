import random
secret = random.randint(1, 10)
print("devine un nombre entre 1 et 10, tu as 3 essais!")
for essai in range(3) :
    devine = int(input("ton nombre :"))
    if devine == secret :
        print("bravo! tu as gagne!")
        break
    elif devine < secret :
        print("c'est plus grand !")
    else:
        print("c'est plus petit")    
