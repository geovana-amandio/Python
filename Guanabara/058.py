def main():

    from random import randint

    tent = 1

    n_computador = randint(0,10) 

    n_jogador = int(input("Digite o seu palpite: "))

    while n_jogador != n_computador:

        tent += 1

        print(f"Seu papilte {n_jogador} estava errado, a resposta certa era {n_computador}")

        n_computador = randint(0,10)

        n_jogador = int(input("Digite o seu palpite: "))

    print(f"Parabéns! voce acertou com o palpite {n_computador} em {tent} tenativas")
main()

"""acertou = False

while not acertou:
    
    jogador = int.....
     
    if jogador == computador:
         acertou = True """
