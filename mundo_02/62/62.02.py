# Melhore o desafio 61, perguntando ao usuário se ele quer mostrar mais alguns termos. O programa encerra quando ele disser que quer mostrar 0 termos.

print(f'Vamos criar uma Progressão Aritmética?')
primeiro3 = int(input('Digite o primeiro número da PA: '))
razao3 = int(input('Digite a razão da PA: '))
termo3 = primeiro3
operacao3 = 1
quantidade3 = 0
mais3 = 10

while mais3 != 0:
   quantidade3 = quantidade3 + mais3
   while operacao3 <= quantidade3:
      termo3 = termo3 + razao3
      print(f'{termo3}', end=' - ')
      operacao3 += 1
   print('PAUSA')
   mais3 = int(input('Deseja ver mais quantos termos? '))
print(f'Operação finalizada com {quantidade3} termos mostrados.')
print('FIM')