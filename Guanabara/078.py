def main():

    valor = []

    quant = 0 

    for i in range(0,5):

        valor.append(int(input("Digite um número: ")))

    maior = max(valor)
    menor = min(valor)

    for pos, v in enumerate(valor):
        if v == maior:
            print(f"{pos}")

    for pos, v in enumerate(valor):
        if v == menor:
            print(f"{pos}")


main()