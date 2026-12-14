def main():

    elementos = maior = menor = soma = cont =0
    
    while cont == 0:

        n = int(input("Digite um número inteiro: "))


        if elementos == 0:

            maior = menor = n
        
        else:

            if n > maior :

                maior = n

            if n < menor:

                menor = n


        elementos += 1

        soma += n

        cont = int(input("Deseja continuar? [0]SIM / [-1]Não: ")) # mudar para str


        while cont !=0  and cont != -1:

            print("Digite um comando válido ")

            cont = int(input("Deseja continuar? [0]SIM/[-1]Não: "))


    print("O programa está sendo encerrado ...")
    print(f"A média entre os {elementos} elementos é {soma/elementos: .2f}, o maior número é {maior} e o menor é {menor}")

main()



