#ex.11 - Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade de tinta necessária para pintá-la, sabendo que cada litro de tinta pinta uma área de 2 metros quadrados.
L=float(input("Digite a largura da parede em metros: "))
H=float(input("Digite a altura da parede em metros: "))
A=L*H
Tinta=A/2
print('A área da parede é: {} metros quadrados.'.format(A))
print('A quantidade de tinta necessária é: {} litros.'.format(Tinta))
