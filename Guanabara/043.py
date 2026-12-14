def main ():

    alt = float(input("Digite a sua altura: "))
    peso = float(input("Digite o seu peso: "))

    imc = peso / alt**2

    if imc < 18.5:

        print("Abaixo do peso")

    elif  18 <= imc < 25:

        print("Peso ideal")

    elif 25 <= imc <= 30:

        print("Sobrepeso")

    elif  30 <= imc < 40:

        print("Obesidade")

    else:

        print("Obesidade mórbida")

    print("O IMC é {:.2f}".format(imc)) 
main ()