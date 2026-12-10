# Desenvolva um programa que leia o comprimento de três retas e diga ao usuário se elas podem ou não formar um triângulo.

medida1 = float(input('Digite o valor de uma das medidas: '))
medida2 = float(input('Digite o valor de outra medida: '))
medida3 = float(input('Digite o valor de da última medida: '))
print()

if medida1 > medida2 and medida1 > medida3:
  if medida1 < (medida2 + medida3):
    print('Com essas medidas é possível formar um triângulo.')
  else:
    print('Com essas medidas não é possível formar um triângulo.')
elif medida2 > medida1 and medida2 > medida3:
  if medida2 < (medida1 + medida3):
    print('Com essas medidas é possível formar um triângulo.')
  else:
    print('Com essas medidas não é possível formar um triângulo.')
else:
  if medida3 < (medida1 + medida2):
    print('Com essas medidas é possível formar um triângulo.')
  else:
    print('Com essas medidas não é possível formar um triângulo.')