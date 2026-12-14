def main ():

    n1= float (input("Digite o primeiro valor: "))
    n2 = float (input("Digite o segundo valor: "))

    escolha = 0
    soma= 0
    mult = 0

    while escolha  != 5:

        escolha = int(input('''Escolha uma das opções do menu:
        [1] Somar
        [2] Multiplicar
        [3] maior
        [4] novos números
        [5] saior do programa
        '''))

        if escolha == 1:

            soma = n1 + n2

            print(soma)

        elif escolha == 2:

            mult = n1 * n2

            print(mult)

        elif escolha == 3:

            if n1 > n2:

                print(f"{n1} é maior do que {n2}")

            else :

                print(f"{n2} é maior do que {n1}")

        elif escolha == 4:
            print("Digite os novos números")
            n1 = int(input())
            n2 = int(input())

        elif escolha == 5:

            print("Encerrando programa..")

        else: 

            print("Escolha um valor válido ")

    print("Programa encerrado")

main ()