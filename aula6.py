# Aula 6A - Operadores Aritméticos
n1=int(input("digite o primeiro número: "))
n2=int(input("digite o segundo número: "))
s=n1+n2
print('a soma entre {0} e {1} é igual a {2}'.format(n1, n2, s)) 
print(type(s), type(n1), type(n2)) # numero inteiro
# str é uma cadeia de caracteres(string)

# Aula 6B - Testes
n1 = float(input("digite um número: "))
print(type(n1)) # numero decimal
n2 = bool(input("digite um número: "))
print(type(n2)) #se tiver um valor sera True e False caso nada seja digitado
n3 = input("digite algo: ")
#exemplos de testes
print(n3.isnumeric()) #verifica se o valor digitado é um número
print(n3.isalpha()) #verifica se o valor digitado é uma letra
print(n3.isalnum()) #verifica se o valor digitado é alfanumérico
print(n3.isupper()) #verifica se o valor digitado é maiúsculo
print(n3.islower()) #verifica se o valor digitado é minúsculo
print(n3.isspace()) #verifica se o valor digitado é espaço
print(n3.isprintable()) #verifica se o valor digitado é imprimível

# exercicio 3
# crie um programa que leia dois números e leia a soma entre eles
n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
s = n1 + n2
print('A soma entre {} e {} é igual a {}'.format(n1, n2, s))

# exercício 4
# faça um programa que leia algo pelo teclado e mostre na tela o seu tipo primitivo e todas as informações possíveis sobre ele
n = input("Digite algo: ")
print("O tipo primitivo desse valor é:", type(n))
print("É um número?", n.isnumeric())
print("É alfabético?", n.isalpha())
print("É alfanumérico?", n.isalnum())
print("Está em maiúsculas?", n.isupper())
print("Está em minúsculas?", n.islower())
