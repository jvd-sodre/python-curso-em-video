#ex. 20 - um professor quer sortear a ordem de apresentação de trabalhos dos seus quatro alunos. Faça um programa que ajude ele, lendo o nome deles e escrevendo a ordem sorteada.
from random import shuffle
aluno1 = input("Digite o nome do primeiro aluno: ")
aluno2 = input("Digite o nome do segundo aluno: ")
aluno3 = input("Digite o nome do terceiro aluno: ")
aluno4 = input("Digite o nome do quarto aluno: ")
lista = [aluno1, aluno2, aluno3, aluno4]
shuffle(lista)
print('A ordem de apresentação é: {}'.format(lista))
