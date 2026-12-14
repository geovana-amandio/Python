
#Comando import para trazer coisas das bibliotecas 
#para importar coisas especificas é usado o from antes 

#ceil - arrendonda para cima
#floor - arredonda para baixo
#trunc -  tira o que tem na virgula para frente
#pow - potencia
#sqrt - raiz quadrada
#factorial - fatorial 

import math

num = int(input("Digite um número: "))

raiz = math.sqrt(num)

print("A raiz de {} é igual a {:.2f}".format(num,raiz))

from math import sqrt,floor

num = int(input("Digite um número: "))

raiz = sqrt(num)

print("A raiz é {}".format(raiz))

import random

num = random.random()
print(num)

num = random.randint(1,25)
print(num)

#Biaxar a bibliote de emoji