#Desafio 28

import random

n1 = random.randint(1,5)

n2= int(input("Adivinhe o número entre 0 e 5\n"))

if n1 == n2:

    print("Parabéns, voce acertou!\n")

else:

    print("O computador venceu!\n")

print("O número era {}\n".format(n1))