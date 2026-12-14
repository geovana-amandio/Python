def main():

    termo = int(input("Digite o primeiro: "))

    razão = int(input("Digite a razão: "))

    print(f"{termo}")

    for i in range(0,10):# tem a opção de pular a razão aqui 

        termo += razão

        print(f"{termo}")

main()

# Tem outra forma de escrever