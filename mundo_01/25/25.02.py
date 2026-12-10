# Crie um programa que leia o nome de uma pessoa e diga se ela tem 'Silva' no nome.

nome4 = input('Digite seu nome: ').strip()
print()

print('O nome contem o sobrenome "SILVA"?', 'silva' in nome4.lower())