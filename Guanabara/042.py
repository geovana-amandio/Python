def main():

    r1 = float(input("Digite o primeiro segmento: "))
    r2 = float(input("Digite o Segundo segmento: "))
    r3 = float(input("Digite o Terceito segmento: "))

    if  r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:

        print("Os segmentos acima PODEM formar um triangulo!")

        if r1 == r2 == r3:

            print("Esse triangulo é EQUILÁTERO")

        elif r1 == r2 or r1 == r3 or r2 == r3:# aqui para varificação final daria para adicionar diferença ao terceiro 

            print("Esse traingulo é ISÓSCELES")

        else: 

            print("Esse triangulo é ESCALENO")

    else: 

        print("Os segmentos acima Não podemm forma um triangulo!")

main()