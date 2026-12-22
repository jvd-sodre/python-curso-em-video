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
salario_hora=salario_diario/8
salario_minuto=salario_hora/60
print('Você ganha por semana: {}'.format(salario_semanal))
print('Você ganha por dia: {}'.format(salario_diario))
print('Você ganha por hora: {}'.format(salario_hora))
print('Você ganha por minuto: {}'.format(salario_minuto))

