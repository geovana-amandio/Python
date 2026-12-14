def main ():

    elementos = soma = num = 0


    while num != 999:

        num = int(input("Digite um número inteiro: "))

        if num == 999:

            break 

        soma += num 
        elementos += 1

    print(f"foram lidos {elementos} e a soma deu {soma}")

main()
