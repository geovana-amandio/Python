def main():

    num= int(input("Digite um número inteiro: "))

    opções= int(input("Escolha uma das bases de conversão:\n [1] Converter para BINÁRIO\n [2] Converter para OCTAL\n [3] Converter para HEXADECIMAL\n"))

    print("Sua opção é {}".format(opções))

    if opções == 1:

        print("{} convertido para Binário é igual a {}".format(num,bin(num)[2:]))

    elif opções ==2:

        print("{} convertudo para OCTAL é igual a {}".format(num,oct(num)[2:]))

    elif opções==3:

        print("{} convertdo para HEXADECIMAL é igual a {}".format(num,hex(num)[2:]))

    else:

        print("Opção inválida, tente novamente")


# tres aspas da para colocar um texto de varios linhas

main()