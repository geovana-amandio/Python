def  main ():

    Valor_casa = float(input("Digite o valor da casa: "))
    salário= float(input("Digite o valor do seu salário: "))
    anos = int(input("Em quantos anos será paga: "))

    if (Valor_casa/anos/12)<(salário*30/100):

        print("A prestação vai ser: {:.2f}".format(Valor_casa/anos/12))

    else:

        print("Emprestimo de {:.2f} negado".format(Valor_casa/anos/12)) 

main()