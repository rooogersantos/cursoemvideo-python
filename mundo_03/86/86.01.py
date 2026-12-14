# Crie um programa que crie uma matriz de dimensão 3x3 e preencha com valores lidos pelo teclado. No final, mostre a matriz na tela, com a formatação correta.

matriz = [[],[],[]]

for a in range(0, 3):
    for b in range(0, 3):
        print('-' * 30 )
        matriz[a].append(int(input('Digite um número: ')))
print('=' * 30 )

for a in range(0, 3):
    for b in range(0, 3):
        print(f'[{matriz[a][b]}]', end=' ')
    print()
print('=' * 30 )