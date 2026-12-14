def main():

    from math import factorial

    num = int(input("Digite o número que deseje saber o fatorial: "))

    i = 1

    mult = 0

    fat = 1

    if num != 0:

        while i <= num :

            fat *= i 

            i += 1

        print(f"O fatorial de {num} é igual {fat}") 

    else : 

        print("Digite um valor válido")


    fatorial = factorial(num)


    print(fatorial)



main()