#Correção do exercicio da aula 4

#Desafio 3

n1= int(input("Digite o primeiro número\n"))
n2= int(input("Digite o segundo número\n"))

soma = n1 + n2

print("A soma dos dois números é igual a \n", soma)

print("A soma dos dois números é {}".format(soma))

#int = números inteiros
#float = ponto flutuante 
#bool = True ou False
#str = "olá mundo"

#Se não especificar o tipo de variável, sempre vai entender como str

#concatenação - juntar str 

print("A soma entre {} e {} vale {}".format(n1,n2,soma))

n=bool(input("Digite um valor"))
print(n)


# os "is" alguma coisa é usado para verificar o tipo 

#Desafio 4

x = input("Digite algo: \t")
print("O tipo primitivo desse valor é",type(x))
print("É alfanumerico?", x.isalnum())
print("É alfabetico ?", x.isalpha())
print(x.isascii())
print(x.isdecimal())
print(x.isdigit())
print(x.isidentifier())
print("Está em minuscula ?",x.islower())
print("É um número ?", x.isnumeric())
print(x.isprintable())
print("Só tem espaços ?", x.isspace())
print("Está capitalizada ?", x.istitle())
print("Está em mauiusculo ?",x.isupper())