
def main ():

    preço_normal = float(input("Digite o preço do produto:"))

    print('''Escolha a condição de pagamento: 

        [1] Dinheiro/cheque
        [2] Cartão 
        [3] 2x no cartão
        [4] 3x ou mais\n''')

    condiçao_pag = int(input("Qual é a opção escolhida ? "))

    if condiçao_pag == 1:

        print("O valor em dinheiro/cheque é de R${:.2f}".format(preço_normal-10/100))

    elif condiçao_pag == 2:

     print("O preço em 1x no cartão é de R${:.2f} com {} de desconto".format(preço_normal-(preço_normal*5/100),preço_normal*5/100 ))

    elif condiçao_pag == 3:


       print("o preço em 2x no cartão é de R${:.2f} sem descontos e sem juros".format(preço_normal))

    else:

       print("O preço em 3x ou mais no cartão é de R${:.2f} com {} de juros".format(preço_normal+(preço_normal*20/100), preço_normal*20/100))

main() 