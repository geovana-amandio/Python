
#metodo tem parentesses no final 

tempo = int(input("Quantos anos tem seu carro? \n"))

if tempo <=3:
    print("Seu carro é novo")
else:
    print("Seu carro é velho")

print("--FIM--\n")

#Condição simplificada:

print("Carro novo" if tempo<=3 else "Carro velho\n")

nome = str(input("Qual é o seu nome: "))

if nome == "Geovana":
    print("Que nome lindo voce tem!")

else:
    print("Seu nome é tão normal!")

print("Bom dia, {}!".format(nome))

n1 = float(input("Digite a primeira nota:: "))
n2 = float(input("Digite a segunda nota: "))

m =(n1+n2)/2

print("Sua média é {:.1f}".format(m))

if m >= 6.0:
    print("Sua média foi boa! PARABÉNS!")

else:
    print("Sua média foi ruim! ESTUDE MAIS!")