#Desafio 19

import random

n1 = input("Digite o nome do primeiro aluno: ")
n2 = input("Digite o nome do quarto aluno: ")
n3 = input("Digite o nome do terceito aluno: ")
n4 = input("Digite o nome do quarto aluno: ")

lista = [n1,n2,n3,n4]

choose = random.choice(lista) #escolher um dentro da lista

print("O aluno escolhido foi {}".format(choose))