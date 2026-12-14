def main():
    #Não entendi tão bem 

    termo = int(input("Digite o termo : "))
    razão = int(input("Digite a razão: "))

    i = 0

    total  = 0

    mais = 10

    while mais != 0:

        total += mais

        while i < total :

            print(f"{termo}", end=' ')

            termo +=  razão 

            i += 1

        print("Pausa")

        mais = int(input("Quantos termos voce quer mostar a mais? "))


    print("Acabou")

main()