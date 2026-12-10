# Crie um programa que leia o nome de uma pessoa e diga se ela tem 'Silva' no nome.

nome = input('Digite um nome completo: ').strip().upper()
print()

if 'SILVA' in nome:
    print('A palavra "SILVA" faz parte desse nome!')
else:
    print('A palavra "SILVA" não faz parte desse nome!')