# Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo retângulo, calcule e mostre o comprimento da hipotenusa.

cateto1 = float(input('Digite a medida do cateto maior: '))
cateto2 = float(input('Digite a medida do cateto menor: '))
hipotenusa = ((cateto1 * cateto1) + (cateto2 * cateto2)) ** (0.5)

print(f'A medida da hipotenusa é {hipotenusa:.2f}.')