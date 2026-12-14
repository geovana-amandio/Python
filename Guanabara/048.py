def main():

    soma = 0

    count = 0

    for i in range(3,500,3):

        if i % 2 != 0:

         count += 1

         soma += i

    print(f"A soma dos {count} números é {soma} ")

main()