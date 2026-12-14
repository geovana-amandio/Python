def main():


    idade = maior_idade = sexo_H = meninas =  0

    while True:

        print("-"*15)

        print("Cadastre uma pessoa")

        print("-"*15)

        idade = int (input("Digite a idade da pessoa: "))

        while True:

                sexo = str(input("Digite o sexo da pessoa: [F]/[M] ")).upper().strip()[0]


                if sexo in "FM":

                    break 


        if idade > 18 :

            maior_idade +=1

        if sexo == "M":

            sexo_H += 1

        if sexo == "F" and idade < 20 :

            meninas += 1

        resposta = str (input("Deseja continuar?[S] / [N] ")).upper().strip()[0]

        if resposta == "N":

            break

    print("Programa está sendo encerrado ...")

    print(f'''    {maior_idade} com mais de 18
    {sexo_H} homens cadastrados
    {meninas} mulheres com menos de 20''')

main()







