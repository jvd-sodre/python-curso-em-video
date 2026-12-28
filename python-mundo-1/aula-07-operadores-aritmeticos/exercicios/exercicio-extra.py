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
