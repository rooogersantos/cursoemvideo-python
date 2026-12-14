# Crie um programa que crie uma matriz de dimensão 3x3 e preencha com valores lidos pelo teclado. No final, mostre a matriz na tela, com a formatação correta.

matriz_02 = [[0, 0, 0],[0, 0, 0],[0, 0, 0]]

for l in range(0, 3):
    for c in range(0, 3):
        print('-' * 45 )
        matriz_02[l][c] = int(input(f'Digite um número para a posição [{l}, {c}]: '))

print('=' * 45 )
for l in range(0, 3):
    for c in range(0, 3):
        print(f'[{matriz_02[l][c]:^5}]', end=' ')
    print()
print('=' * 45 )