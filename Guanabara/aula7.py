#Operadores aritméticos 

# Adição +
# subtração -
# Multiplicação *
# Divisão /
# Potencia **
# Divisão inteira //
# Resto da divisão %

# A ordem de precedencia da / * // % são iguais

# Chaves são usadas em listas 

print(pow(4,2))

nome  = input("Qual é o seu nome?")

print("Prazer em te conhcer, {:>20}!".format(nome))
print("Prazer em te conhcer, {:-^20}!".format(nome))

# raiz quadrada é o numero com potencia de  1/2

n1 = int(input("Digite o primeiro valor: "))
n2 = int(input("Digite o segundo valor: "))

s = n1 + n2
m = n1 * n2
d = n1 / n2
di = n1 // n2
e = n1 ** n2

print("A soma vale {}".format(n1+n2))

print("A soma é {}, o produto é {} e a divisão é {:.3f} e a ".format(s,m,d), end=" ")
print("divisão inteira é {} e a potencia é {}\n".format(di,e))

#Desafio 5

n = int(input("Digite o número para saber seu sucessor e antecessor: "))

print("O antecessor de {} é {} e sucessor é {}".format(n,n-1,n+1))

#Desafio 6

n = int(input("Digite um número para saber o dobro, o tripo e a raiz quadrada: "))

print("O dobro o número {} é {}, o triplo é {} e a raiz quadrada é {}\n".format(n, n*2,n*3,n**(1/2)))

# Desafio 7

n1 = int(input("Digite a primeira nota: "))
n2 = int(input("Digite a segunda nota: "))

print("A média entre as notas {} e {} é {}".format(n1,n2,(n1+n2)/2))

#Desafio 8

metros = int(input("Digite o volar em metros para conversão"))

print("O valor {} em centimetros é {} e em mmilimetros é {}".format(metros, metros*100, metros * 1000))

#Desafio 9

n= int(input("Digite um número para saber sua tabuada: "))

print("A tabuada de {}:".format(n))

print("1x{}={}\n2x{}={}\n3x{}={}\n4x{}={}\n5x{}={}\n".format(n,n*1,n,n*2,n,n*3,n,n*3,n,n*5))
print("6x{}={}\n7x{}={}\n8x{}={}\n9x{}={}\n10x{}={}\n".format(n,n*6,n,n*7,n,n*8,n,n*9,n,n*10))

#Desafio 10

din = float(input("Digite o valor diposnível na sua carteira:"))

print("O valor em dolar correnponde ao seu valor em reais é{:.2f}".format(din/3.27))

#Desafio 11

larg = float(input("Digite a largura: "))
alt = float(input("Digite a altura: "))

print("A área total é {:.2f}e aquantidade de tinta necessária para pinta-la é {:.2f} litros".format(larg*alt,(larg*alt)/2))

#Desafio 12

preco = float(input("Digite o preço de um produto: "))

print("O valor do produto com 5 porcento de desconto é {}".format(preco-(preco*5/100)))

#Desafio 13

salario = float(input("Digite o slario atual: "))

print("O valor do salário com 15 porcento de aumento é {}".format(salario+(salario*15/100)))