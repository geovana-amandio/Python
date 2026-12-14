#Desafio 22

nome = str(input("Digite o seu nome completo: ")).strip()

print("Seu nome em maiúsculo é {}",format(nome.upper()))
print("Seu nome em minúscolu é {}".format(nome.lower()))
print('Seu nome tem aoo todo {}'.format(len(nome) - nome.count(" ")))
print("Seu primeiro nome tem {} letras".format(nome.find(" ")))

separa = nome.split()
print("Seu primeiro nome é {} e tem {} letras".format(separa[0], len(separa[0])))