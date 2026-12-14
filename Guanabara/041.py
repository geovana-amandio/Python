def main():

    from datetime import date

    ano = int(input("Digite seu ano de nascimento: "))

    atual = date.today().year

    idade = atual - ano

    print("Como o atleta tem {} anos a categoria dele(a) é: ".format(idade))

    if idade <= 9:

        print("Categoria Mirim")

    elif idade <= 14:

        print("Categoria Infantil")

    elif idade <= 19:

        print("Categoria Junior")

    elif  19 < idade <= 20:

        print("Categoria Senior")

    else:

        print("Categoria Master")

main()