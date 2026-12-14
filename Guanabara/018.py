#Desafio 18

import math

num = float(input("Digite um número: "))

seno = math.sin(math.radians(num))
cos = math.cos(math.radians(num))
tang = math.tan(math.radians(num))

print("O número {} tem seno {:.2f}, cosseno {:.2f} e tangente {:.2f}".format(num,seno,cos,tang))

# As informações trigonométrica são em radianos 