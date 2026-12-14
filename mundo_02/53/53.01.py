# Crie um programa que leia uma frase qualquer e diga se ela é um palíndromo, desconsiderando os espaços.

frase1 = input('Digite uma frase: ').upper().replace(" ", "").strip()
frase2 = frase1[::-1]

if frase1 == frase2:
  print('É PALÍDROMO!')
else:
  print('NÃO É PALÍNDROMO!')