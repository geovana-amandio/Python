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