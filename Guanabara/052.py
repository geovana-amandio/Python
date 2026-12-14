def main():

    num = int(input("Digite um numero inteiro: "))

    if num <= 1:

        print("Esse número não é primo")


    else: 

       for i in range (2,num):


            if  num % i == 0 :

                print(f"Esse numero não é primo, pois é dvisivel por {i}")

                break

       else:
        
           print ("Esse número é primo ")

main()

# Tem outra forma de fazer