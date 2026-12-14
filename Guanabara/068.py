def main():

    from random import randint

    print("=-"*15)

    print("Vamos jogar par ou ímpar")

    print("=-"*15)

    valor = computador = vezes= soma =0

    while True:

        valor = int(input("Diga um valor: "))

        computador = randint(0,11)

        jogada = str(input("Par ou Ímpar? [P/I] ")).upper().strip()[0]

        print("-"*15)

        print(f"Voce jogou {valor} e computador {computador}.", end= " ")


        soma = computador + valor

        if soma % 2 == 0:

            print(f"Total de {soma} DEU PAR")

            print("-"*15)


            if jogada == "P":

                print("Voce venceu")
                print("Vamos jogar novamente...")

                vezes += 1

            else:

                print("Voce perdeu!")

                break 

        else :

            print(f"Total de {soma} DEU ÍMPAR")

            print("-"*15)

            if jogada == "I":

                print("Voce venceu")
                print("Vamos jogar novamente...")
                vezes+=1

            else:

                print("Voce perdeu")

                break 

    print(f"Game over! voce venceu {vezes} vezes")

main()