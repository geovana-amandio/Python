def main():

    posição = pares  = 0


    tupla = (
    
    int(input("1º: ")),
    int(input("2º: ")),
    int(input("3º: ")),
    int(input("4º: ")),

    )

    print(tupla)

    print(f"O valor 9 aparce {tupla.count(9)} vezes")

    if 3 in tupla :

        print(f"O valor 3 aparece na posição {tupla.index(3)+1}ª posição")


    else :

        print("O valor 3 não aparece em nenhuma posição")

    for i in tupla:

        if i  % 2 == 0:

            print(f"O valores pares digitados foram {i}", end = " ")

main()