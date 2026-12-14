def main():

    from datetime import date

    count_maior=0
    count_menor = 0

    for i in range(1,8):

        ano = int(input(f"Digite o ano de nascimento da {i}: "))

        idade = date.today().year - ano
        
        if idade >= 18:

            count_maior +=1

        else:

            count_menor += 1

        
    print(f"{count_menor} pessoas ainda não atingiram a maioridade e {count_maior} já atingiram")

main()