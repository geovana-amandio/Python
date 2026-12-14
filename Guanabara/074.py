def main():

    #Questão das tuplas serem imutáveis 

    from random import randint

    
    """tupla = ()
    num = menor = maior = quant = 0

    while True :

        num = randint(0,25)

        tupla[quant] = num 

        if len(tupla) == 5:

            break 

        quant += 1

    print(tupla)

        
    for i in range(0,5):

        if i == 0:

            menor = maior = tupla[0]

        else:

            if tupla[i] > maior:

                maior = tupla[i]

            if tupla [i] < menor :

                menor = tupla [i]

    print(f"O menor número é {menor} e o maior é {maior}")   """


    tupla = (

        randint(0,25),
        randint(0,25),
        randint(0,25),
        randint(0,25),
        randint(0,25)
    )

    print("Números sorteados:", tupla)
    print(f"O menor número é {min(tupla)} e o maior {max(tupla)}")

main()

    



