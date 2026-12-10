# 26. Faça um programa que leia uma frase pelo teclado e mostre:

# Quantas vezes aparece a letra 'a';
# Em que posição ela aparece pela primeira vez;
# Em que posição ela aparece pela última vez.

frase5 = input('Escreva uma frase qualquer: ').upper().strip()
print()

print(f'A letra A aparece {frase5.count('A')} vezes na frase')
print(f'A primeira letra "A" apareceu na posição {frase5.find('A')+1} da frase.')
print(f'A última letra "A" apareceu na posição {frase5.rfind('A')+1} da frase.')