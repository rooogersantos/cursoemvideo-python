# Faça um programa que leia um número de 0 a 9999 e mostre na tela cada um dos dígitos separados.

numero = input('Digite um número de 0 a 9999: ')

print()
print(f'Analisando... Número informado: {numero}')

print()
print(f'Unidade: {numero[3]}')
print(f'Dezena: {numero[2]}')
print(f'Centena: {numero[1]}')
print(f'Unidade de milhar: {numero[0]}')