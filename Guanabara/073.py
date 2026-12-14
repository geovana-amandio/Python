def main():

    Times = (
    "Flamengo",
    "Palmeiras",
    "Cruzeiro",
    "Fluminense",
    "Bahia",
    "Athletico-PR",
    "Santos",
    "Red Bull Bragantino",
    "Vasco",
    "Atlético-MG",
    "São Paulo",
    "Corinthians",
    "Coritiba",
    "Vitória",
    "Mirassol",
    "Grêmio",
    "Botafogo",
    "Internacional",
    "Remo",
    "Chapecoense",
    )

    print("Os cinco primeiros são: ", Times[0:5])

    print("\nOs quatro ultimos são: ", Times [-4:])

    print("\nEm ordem alfabetica: ", sorted(Times))

    print(f"\nA Chapecoense está em: {Times.index("Chapecoense")+1} posição")


main()


    