# Escreva um programa que leia um valor em metros e exiba convertido em centímetros e milímetros

metros = float(input('Digite uma medida em metros: '))
print(f'Valor em centímetros: {metros * 100:.0f}cm')
print(f'Valor em milímetros: {metros * 1000:.0f}mm')