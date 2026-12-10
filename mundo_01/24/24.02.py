# Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com a palavra 'Santo'.

nome_cidade2 = input('Digite o nome de uma cidade: ').strip()
print()

print(nome_cidade2[:5].lower() == 'santo')