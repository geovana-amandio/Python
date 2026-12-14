#Desafio 31

d = int(input("Digite a destancia: "))

if d <= 200:
    print("O valor da viagem de {} Km foi de R$ {}".format(d,d*.5))

else:
    print("O valor da viagem de {} Km foi de R$ {}".format(d,d*.45))