def main():

    from random import randint

    soma = 0
    n_homem_velho = 0
    homem_velho = 0
    mulher_nova =0

    for i in range (1,5):

        print("-"*5 + f" {i} PESSOA" + 5*"-")

        Nome = str(input(f"Digite o nome da pessoa {i}: "))
        Idade = int(input(f"Digite a idade da pessoa {i}: "))
        Sexo = str(input(f"Digite o genero da pessoa {i} [M/f]: ")).strip().upper()


        soma += Idade

        if Sexo == "M" and Idade > homem_velho:

            homem_velho = Idade

            n_homem_velho= Nome

        if Sexo == "F" and Idade < 20 :

            mulher_nova += 1

    print("-"*5 + f" {i} PESSOA" + "-"*5)
    print(f"A média de idade do grupo é {soma/4} anos ")
    print(f"O homem mais velho tem {homem_velho} anos e se chama {n_homem_velho}")
    print(f"Ao todo são {mulher_nova} mulheres com meonos de 20 anos")

main()





    

    


    
