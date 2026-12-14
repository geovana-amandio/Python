#Desafio 27

nome = str(input("Digite seu nome completo: \n")).strip()
n = nome.split()

print("Prazer em te conhecer!")
print("O seu primeiro nome é {}".format(n[0]))
print("O seu último nome é {}".format(n[len(n)-1]))