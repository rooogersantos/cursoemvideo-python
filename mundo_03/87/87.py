# Aprimore o desafio anterior, mostrando no final:

# A) A soma de todos os valores pares digitados.
# B) A soma dos valores da terceira coluna.
# C) O maior valor da segunda linha.

matriz03 = [[],[],[]]

for a in range(0, 3):
    for b in range(0, 3):
        print('-' * 50 )
        matriz03[a].append(int(input('Digite um número: ')))
print('=' * 50 )

somapares = somacoluna = maiorvalor = 0

for a in range(0, 3):
    for b in range(0, 3):
        print(f'[{matriz03[a][b]}]', end=' ')
    print()
print('=' * 50 )

for a in range(0, 3):
    for b in range(0, 3):
        if matriz03[a][b] % 2 == 0:
            somapares += matriz03[a][b]
print(f'A soma dos números pares é {somapares}')
print('=' * 50 )

for a in range(0, 3):
    somacoluna += matriz03[a][2]
print(f'A soma dos números da terceira coluna é {somacoluna}')
print('=' * 50 )

for b in range(0, 3):
    if b == 0:
        maiorvalor = matriz03[1][b]
    if maiorvalor < matriz03[1][b]:
        maiorvalor = matriz03[1][b]
print(f'O maior número da segunda linha é {maiorvalor}')
print('=' * 50 )