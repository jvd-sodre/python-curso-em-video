#ex.9 - Faça um programa que leia um número inteiro qualquer e mostre na tela a sua tabuada.
n=int(input("Digite um número inteiro: "))
for i in range(1, 11):
    print('{} x {} = {}'.format(n, i, n*i))
