# ULTILIZANDO MODULOS
# Exemplo de modulos
#import math - faz com que seja possivel utilizar funções matemáticas
#exemplos
#from math import ceil, floor, trunc, pow, sqrt, factorial - faz com que seja possivel utilizar arredondamento para cima, para baixo e truncamento, alem de potencia, raiz quadrada e fatorial respectivamente

# Aula 8
import math
num = int(input("Digite um número: "))
raiz = math.sqrt(num)
print('A raiz quadrada de {} é: {}'.format(num, math.ceil(raiz))) # arredonda para cima
num = float(input("Digite um número: "))
raiz = math.sqrt(num)
print('A raiz quadrada de {} é: {:.2f}'.format(num, math.floor(raiz))) # arredonda para duas casas decimais para baixo


import random
num = random.random() # gera um número aleatório entre 0 e 1, mas se fosse utilizado random.randint(1, 10) geraria um número aleatório entre 1 e 10
print('O número aleatório gerado é: {}'.format(num))


import emoji
print(emoji.emojize('Olá, Mundo! :earth_americas:', language='alias')) # exibe o emoji da terra americana, nesse caso nao é necessário instalar a biblioteca emoji, mas em outros casos é necessário instalar a biblioteca desejada, e oque deve ser feito é utilizar o comando pip install nome_da_biblioteca.

