# Escreva um programa que leia dois numeros inteiros e compare-os, mostrando na tela uma mensagem:

# O primeiro valor é o maior
# O segundo valor é o maior
# Não existe valor maior, os dois são iguais

print('-=' * 22)
num1 = int(input('Digite um número inteiro: '))
num2 = int(input('Digite outro número inteiro: '))
print('-=' * 22)

if num1 > num2:
  print('O primeiro valor é o maior!')
elif num1 < num2:
  print('O segundo valor é o maior!')
else:
  print('Não existe valor maior, os dois são iguais!')
print('-=' * 22)