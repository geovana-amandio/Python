def main():

    num = 0
    i = 1


    while True:

        num= int(input("Quer ver a tabuada de qual valor? "))

        if num < 0:
            break

        print("-"*15)

        for i in range(1,11):

             print( f"{num} x {i} = {num*i}" )


        print("-"*15)


    print("Programa encerrado")

main()

        



