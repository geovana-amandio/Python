#Desafio 34

s = float(input("Digite o seu salário: "))

if s >= 1250.00:
    print("O seu aumento será de R$ {}".format(s*10/100))

else:
    print("O seu aumento será de {}".format(s*15/100))