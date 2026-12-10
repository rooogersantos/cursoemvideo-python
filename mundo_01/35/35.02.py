# Desenvolva um programa que leia o comprimento de três retas e diga ao usuário se elas podem ou não formar um triângulo.

print('-=' * 27)
print('Analisador de triângulos')
print('-=' * 27)
print()

med1 = float(input('Digite o valor da menor medida: '))
med2 = float(input('Digite o valor da maior medida: '))
med3 = float(input('Digite o valor da medida intermediaria: '))
print()

print('-=' * 27)
if med2 < (med1 + med3):
  print('Com essas medidas é possível formar um triângulo.')
else:
  print('Com essas medidas não é possível formar um triângulo.')
print('-=' * 27)