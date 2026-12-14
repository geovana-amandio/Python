def main():

    soma = 0

    count = 0

    for i in range(1,7):

        num = int(input(f"Digite {i} número inteiro: "))

        if num % 2 == 0:

            soma += num
            count += 1

    print(f"A soma dos {count} números pares é {soma}")

main() 

