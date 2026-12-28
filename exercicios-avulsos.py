#ex.1
nome=input("Digite seu nome: ")
print("Olá,",nome,", bem vindo!")
print("Agora vamos coletar algumas informações sobre você.")
dia=input("Digite o dia de seu nascimento: ")
mes=input("Digite o mês de seu nascimento: ")
ano=input("Digite o ano de seu nascimento: ")
print("você nasceu em:",dia,"/",mes,"/",ano,"e seu nome é:",nome)
print("agora vou somar os números que você digitar")
num1=input("Digite o primeiro número: ")
num2=input("Digite o segundo número: ")
soma=int(num1)+int(num2)
print("A soma de",num1,"e",num2,"é:",soma)

#ex.5 - faça um programa que voce digita um número e ele te diz qual seu sucessor e antecessor
n=int(input("Digite um número: "))
s=n+1
a=n-1
print('O sucessor  e o antecessor de {} são respectivamente: {} , {}'.format(n, s, a))

#ex.6 - Crie um algoritmo que leia um número e mostre o seu dobro, triplo e raiz quadrada.
n=int(input("Digite um número: "))
print('O dobro de {} é: {}'.format(n, n*2))
print('O triplo de {} é: {}'.format(n, n*3))
print('A raiz quadrada de {} é: {}'.format(n, n**0.5))

#ex.7 - Faça um programa que leia as duas notas de um aluno, calcule e mostre a sua média.
n=float(input("Digite a primeira nota: "))
n2=float(input("Digite a segunda nota: "))
média=(n+n2)/2
print('A média de {} e {} é: {}'.format(n, n2, média))

#ex.8 - Faça um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros.
m=float(input("Digite um valor em metros: "))
print('O valor em centímetros é: {}'.format(m*100))
print('O valor em milímetros é: {}'.format(m*1000))

#ex.9 - Faça um programa que leia um número inteiro qualquer e mostre na tela a sua tabuada.
n=int(input("Digite um número inteiro: "))
for i in range(1, 11):
    print('{} x {} = {}'.format(n, i, n*i))

#ex.10 - Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela pode comprar.
R=float(input("Digite quanto dinheiro você tem na carteira (em reais): "))
D=R/6
print('Você pode comprar {} dólares com {} reais.'.format(D, R))

#ex.11 - Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade de tinta necessária para pintá-la, sabendo que cada litro de tinta pinta uma área de 2 metros quadrados.
L=float(input("Digite a largura da parede em metros: "))
H=float(input("Digite a altura da parede em metros: "))
A=L*H
Tinta=A/2
print('A área da parede é: {} metros quadrados.'.format(A))
print('A quantidade de tinta necessária é: {} litros.'.format(Tinta))

#ex.12 - Faça um programa que leia o preço de um produto e mostre seu novo preço, com 5% de desconto.
P=float(input("Digite o preço do produto: "))
P_desconto=P*0.95
print('O novo preço do produto com 5% de desconto é: {}'.format(P_desconto))


#ex.13 - Faça um programa que leia o salário de um funcionário e mostre seu novo salário, com 15% de aumento.
S=float(input("Digite o salário do funcionário: "))
S_aumento=S*1.15
print('O novo salário do funcionário com 15% de aumento é: {}'.format(S_aumento))


#ex.14 - Faça um programa que leia o preço de um produto e mostre seu novo preço, com 5% de desconto.
P=float(input("Digite o preço do produto: "))
P_desconto=P*0.95
print('O novo preço do produto com desconto de 5% é: {}'.format(P_desconto))

#ex.15 - Faça um programa que pergunte quanto você ganha por hora e o número de horas trabalhadas no mês. Calcule e mostre o total do seu salário no referido mês.
valor_hora=float(input("Digite quanto você ganha por hora: "))
horas_trabalhadas=float(input("Digite o número de horas trabalhadas no mês: "))
salário=valor_hora*horas_trabalhadas
print('O total do seu salário no referido mês é: {}'.format(salário))

#ex.EXTRA - Faça um programa que pergunte quanto voce ganha por mes e mostre quanto voce ganha por semana, por dia, por hora e por minuto.
salario_mensal=float(input("Digite quanto você ganha por mês: "))
salario_semanal=salario_mensal/4
salario_diario=salario_semanal/7
salario_hora=salario_diario/24
salario_minuto=salario_hora/60
print('Você ganha por semana: {}'.format(salario_semanal))
print('Você ganha por dia: {}'.format(salario_diario))
print('Você ganha por hora: {}'.format(salario_hora))
print('Você ganha por minuto: {}'.format(salario_minuto))

#ex. 16 - crie um programa que leia um número real qualquer pelo teclado e mostre na tela a sua porção inteira. Ex: Digite um número: 6.127, O número 6.127 tem a parte inteira 6.
from math import trunc
num = float(input("Digite um número real qualquer: "))
print('O número {} tem a parte inteira {}'.format(num, trunc(num)))

#ex.17 - faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo retângulo, calcule e mostre o comprimento da hipotenusa.
from math import hypot
co = float(input("Digite o comprimento do cateto oposto: "))
ca = float(input("Digite o comprimento do cateto adjacente: "))
print('O comprimento da hipotenusa é: {:.2f}'.format(hypot(co, ca)))

#ex. 18 - faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo.
from math import radians, sin, cos, tan
angulo = float(input("Digite um ângulo qualquer: "))
print('O ângulo de {} tem o seno de {:.2f}, cosseno de {:.2f} e tangente de {:.2f}'.format(angulo, sin(radians(angulo)), cos(radians(angulo)), tan(radians(angulo)))) # nesse caso o angulo é convertido para radianos, pois as funções seno, cosseno e tangente trabalham com radianos.

#ex. 19 - um professor quer sortear um dos seus quatro alunos para apagar o quadro. Faça um programa que ajude ele, lendo o nome deles e escrevendo o nome do escolhido.
from random import choice
aluno1 = input("Digite o nome do primeiro aluno: ")
aluno2 = input("Digite o nome do segundo aluno: ")
aluno3 = input("Digite o nome do terceiro aluno: ")
aluno4 = input("Digite o nome do quarto aluno: ")
lista = [aluno1, aluno2, aluno3, aluno4]
escolhido = choice(lista)
print('O aluno escolhido foi: {}'.format(escolhido))

#ex. 20 - um professor quer sortear a ordem de apresentação de trabalhos dos seus quatro alunos. Faça um programa que ajude ele, lendo o nome deles e escrevendo a ordem sorteada.
from random import shuffle
aluno1 = input("Digite o nome do primeiro aluno: ")
aluno2 = input("Digite o nome do segundo aluno: ")
aluno3 = input("Digite o nome do terceiro aluno: ")
aluno4 = input("Digite o nome do quarto aluno: ")
lista = [aluno1, aluno2, aluno3, aluno4]
shuffle(lista)
print('A ordem de apresentação é: {}'.format(lista))

#ex. 21 - faça um programa em python que abra e reproduza o áudio de um arquivo mp3.
import pygame
pygame.mixer.init()
pygame.mixer.music.load('ex21.mp3')
pygame.mixer.music.play()
input('Tocando... aperte Enter para parar')

