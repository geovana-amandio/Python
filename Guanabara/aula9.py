#cadeia de caracteres (strings)

frase = "Curso em Vídeo Python"

#fatiamento:

#frase[9]
#frase[9:13]- 9 até o 12
#frase[9:21:2]- 9 até 20 pulando de 2 em 2
#frase[:5]- do zero até o 4
#frase [15:]- 15 em diante
#frase[9::3]- 9 ate o final pulando de 3 em 3

#analisar:

#len(frase)- quantidade de caracteres
#frase.count("o")- contar quantas vezes aparece o o minusculos
#frase.find("deo")- quando começa essa palavra 
# o valor -1 quer dizer que não existe o valor
# "Curso" in frase   

#transformação:

#frase.replace("Python", "Android") - substituir
#frase.upper()- coloca em maiusculo oq não for
#frase.lower()- minusculo
#frase.capitalize()- só o primeiro vai ficar maiusculo 
#frase.title()- tudo depois de um espaço vai ficar maiusculo 
#frase.strip()- remove espaços inuteis
#frase.rstrip()- vai remover só os ultimos espaços
#frase.lstrip()- romove os espaços do inicio

#Divição:

#frase.split()- divide onde estiver espaço gerando uma lista nova

#Junção:

#"-".join(frase)- juntar usando tracinho entre os espaços

frase = "Curso em Vídeo Python "
print(frase[::2])

# tres parentesses pode ser usado no print para escrever textos longos

print(len(frase))

frase= frase.replace("Python", "Android")
print(frase)