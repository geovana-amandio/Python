def main():

    from datetime import date

    atual = date.today().year # Ver isso depois 

    ano = int (input("Digite o seu ano de nascimento: "))

    idade = atual-ano

    print("Quem nasceu em {} tem {} anos em {}".format(ano,idade,atual))

    if idade == 18:

        print("Hora de se alistar ")

    elif idade < 18:

        print("Ainda vai ser alistar daqui a {} anos".format(18-idade))

    else: 

        print("Já passou {} anos do seu tempo de alistamento".format(idade-18))

main()

# adicionar genero e colocar o ano que deveriam se formar 