def main():

    termo = int(input("Digite o termo : "))
    razão = int(input("Digite a razão: "))

    i = 0

    while i < 10:

        print(f"{termo}", end=' ')

        termo +=  razão 

        i += 1

    print("Acabou")

main()

