def main():

    n = int(input("Digite um número inteiro: "))

    i = 0

    anterior  = 0

    atual = 1

    while i < n:

        if i == n - 1:

            print(anterior)

        else : 

            print(anterior, end = "->")

        proximo = anterior + atual
        anterior= atual 
        atual = proximo 

        i += 1

main()

