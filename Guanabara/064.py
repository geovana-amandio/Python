def main():

    n = int(input("Digite um número ou 999 para parar: "))

    soma = quantos =0


    while n != 999:

        quantos += 1

        soma += n 

        n = int(input("Digite um número ou 999 para parar: ")) 

    print(f"A soma dos {quantos} elementos é {soma}")

main()





