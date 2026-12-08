# Faça um programa que leia um número inteiro qualquer e mostre na tela a sua tabuada.

# Usando estrura FOR

numero06 = int(input('Digite um número inteiro: '))

for i in range(10):
   tabuada = numero06 * (i + 1)
   print(f'{numero06} x {i + 1:2} = {tabuada:3}')