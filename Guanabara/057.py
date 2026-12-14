def main():

    Sexo = str(input("Digite o seu sexo[F/M]:  ")).strip().upper()[0]

    while Sexo != "F" and Sexo != "M":

        Sexo = str(input("Valor incorreto. Digite o novamente: ")).strip().upper()


#while sexo not in "fFMn":

    

main()