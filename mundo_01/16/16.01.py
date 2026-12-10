# Crie um programa que leia um número Real qualquer pelo teclado e mostre na tela a sua porção inteira

import math
numero = float(input('Digite un número real: '))
print(f'Número digitado: {numero}.')
print(f'Porção inteira do número digitado: {math.trunc(numero)}.')