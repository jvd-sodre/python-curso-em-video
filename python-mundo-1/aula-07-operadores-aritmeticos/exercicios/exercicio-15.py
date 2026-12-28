#ex.15 - Faça um programa que pergunte quanto você ganha por hora e o número de horas trabalhadas no mês. Calcule e mostre o total do seu salário no referido mês.
valor_hora=float(input("Digite quanto você ganha por hora: "))
horas_trabalhadas=float(input("Digite o número de horas trabalhadas no mês: "))
salário=valor_hora*horas_trabalhadas
print('O total do seu salário no referido mês é: {}'.format(salário))
