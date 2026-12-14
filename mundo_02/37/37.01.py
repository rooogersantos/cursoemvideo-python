# Escreva um programa que leia um número inteiro qualquer e peça para o usuário escolher qual será a base de conversão.

# Binário
# Octal
# Hexadecimal

numero_decimal = int(input('Digite um número inteiro qualquer: '))
print()

print('Você quer converter esse número para que base numérica? ')
base = input('Digite "B" para Binário, "O" para Octal ou "H" para Hexadecimal: ').upper()
print()

while base not in ['B', 'O', 'H']:
   print('Opção inválida! Por favor, escolha B, O ou H.')
   base = input('Digite "B" para Binário, "O" para Octal ou "H" para Hexadecimal: ').upper()
   print()

if base == 'B':
      print(f'Base escolhida: BINÁRIO. O número {numero_decimal} convertido para BINÁRIO é: {bin(numero_decimal)[2:]}')
elif base == 'O':
      print(f'Base escolhida: OCTAL. O número {numero_decimal} convertido para OCTAL é: {oct(numero_decimal)[2:]}')
else:
      print(f'Base escolhida: HEXADECIMAL. O número {numero_decimal} convertido para HEXADECIMAL é: {hex(numero_decimal)[2:].upper()}')