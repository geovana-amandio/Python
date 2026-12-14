#Desafio 17

import math

co = float(input("Digite o valor do cateto oposto: "))
ca = float(input("Digite o valor do cateto adjacente: "))

q1= pow(co,2)
q2= pow(ca,2)

print("O comprimento da hipotenusa dos catetos {} e {} é {:.2f}\n".format(co,ca,math.sqrt(q1+q2)))

# Dara para fazer com a função hypot e expo por 1/2