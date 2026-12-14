def main():

    n1 = float(input("Digite a primeira nota: "))
    n2 = float (input("Digite a segunda nota: "))

    média = (n1+n2)/2

    print("Tirando {:.1f} e {:.1f}".format(n1,n2))

    if média < 5.0:

        print("Reprovado ")

    elif 5.0 <= média <= 6.9:

        print("Recuperação")

    else:

        print("Aprovado")

main()
