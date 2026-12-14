def main():

    peso_menor = 0
    peso_maior = 0

    for i in range(1,6):

        peso = float (input(f"Digite o peso {i}: "))

        if i == 1:

            peso_menor = peso
            peso_maior = peso

        else: 
            if peso > peso_maior:

                peso_maior = peso

            if peso < peso_menor:

                peso_menor = peso 

    print(f"O maior peso foi {peso_maior} e o menor foi {peso_menor}")


main()

