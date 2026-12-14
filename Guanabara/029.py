#Desafio 29

vel = float(input("Digite a velpcidade do carro: "))

if vel > 80:
    print("Voce foi multado no valor de R$: {:.2f}".format((vel-80)*7))