#Desafio 26

frase = str(input("Digite uma frase: \n")).strip().upper()

print("A letra A aparece {} vezes na frase".format(frase.count("A")))
print("A primeira letra A aparceu na posição {}".format(frase.find("A")+1))
print("A última letra A apareceu na posição {}\n".format(frase.rfind("A")+1))