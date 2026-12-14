def main():

    print("-"*20)

    print("LOJA SUPER BARATÃO ")

    print("-"*20)

    preço = soma= 0
    caro = menor = conta =  0

    nome = ""

    while True :

        conta += 1

        produto = str(input("Nome do Produto: "))

        preço = float(input("Preço: R$"))

        while True: 

            escolha = str(input("Quer continuar? [S]/[N]")).upper().strip()[0] 

            if escolha in "SN" :

                break 

        soma+= preço 

        if preço > 1000:

            caro +=1

        if conta == 1:

            menor = preço 

            nome = produto

        elif preço < menor :

            nome = produto

            menor = preço 

    
        if escolha == "N":

            break 


    print("-"*10 + "FIM DO PROGRAMA"+ "-"*10)

    print(f''' O total da compra foi {soma:.2f}
 Temos {caro} produtos custando mais de R$ 1000.00
 O produto mais barato foi {nome} que custa {menor:.2f}''')

main()