def main():

    from random import randint

    from time import sleep

    itens = ("Pedra"," Papel", "Tesoura")

    computador = randint(0,2)

    print('''Suas opções:
    
    [0] PEDRA
    [1] PAPEL
    [2] TESOURA
    ''')

    jogador = int(input("Qual é a sua jogada? "))

    print("Pedra")
    sleep(1)
    print("Papel")
    sleep(1)
    print("Tesoura")
    sleep(2)

   

    print("-="*15)

    print("Computdor jogou {}".format(itens[computador]))
    print("Jogador jogou {}".format(itens[jogador]))



    print("-="*20)

    if computador == 0: #Pedra

        if jogador == 0:

            print("Empate")

        elif jogador == 1:

            print("Jogador ganhou")

        else:

            print("Computador ganhou")

    elif computador == 1: #Papel

        if jogador == 0:

            print("Computador ganhou")

        elif jogador == 1:

            print("Empate")

        else:

            print("Jogador ganhou")

    elif computador == 2: #Tesoura

        if jogador == 0:

            print("Jogador ganhou")

        elif jogador == 1:

            print("Computador ganhou")

        else:

            print("Empate")


    

main()
