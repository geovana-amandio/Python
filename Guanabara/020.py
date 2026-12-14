#Desafio 20

import random

n1 = input("Digite o primeiro nome: ")
n2 = input("Digite o segundo nome: ")
n3 = input("Digite o terceiro número: ")
n4 = input("Digote o quarto número: ")

lista = [n1,n2,n3,n4]

random.shuffle(lista) #ordem aleatória 

print("A ordem de apresentação será ", lista)