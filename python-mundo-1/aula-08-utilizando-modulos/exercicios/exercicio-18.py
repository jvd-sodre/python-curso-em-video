#ex. 18 - faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo.
from math import radians, sin, cos, tan
angulo = float(input("Digite um ângulo qualquer: "))
print('O ângulo de {} tem o seno de {:.2f}, cosseno de {:.2f} e tangente de {:.2f}'.format(angulo, sin(radians(angulo)), cos(radians(angulo)), tan(radians(angulo)))) # nesse caso o angulo é convertido para radianos, pois as funções seno, cosseno e tangente trabalham com radianos.
