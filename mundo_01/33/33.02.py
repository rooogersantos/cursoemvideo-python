# Faça um programa que leia três números e mostre qual é o maior e qual é o menor.

print('Digite três números:')
a = float(input('Primeiro número: '))
b = float(input('Segundo número: '))
c = float(input('Terceiro número: '))
print()

maior = a
if b > a and b > a:
  maior = b
if c > a and c > b:
  maior = c
print(f'O maior número informado é o {maior}.')

menor = a
if b < a and b < c:
  menor = b
if c < a and c < b:
  menor = c
print(f'O menor número informado é o {menor}.')