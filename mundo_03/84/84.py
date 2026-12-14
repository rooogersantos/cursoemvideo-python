# Faça um programa que leia nome e peso de várias pessoas, guardando tudo em uma lista. No final, mostre:

# A) Quantas pessoas foram cadastradas.
# B) Uma listagem com as pessoas com maior peso.
# C) Uma listagem com as pessoas com menor peso.

temp = []
princ = []
mai = men = 0

print('=' * 40)
while True:
    temp.append(str(input('Digite o nome: ')))
    temp.append(float(input('Digite o peso: ')))
    if len(princ) == 1:
        mai = men = temp[1]
    else:
        if temp[1] > mai:
            mai = temp[1]
        if temp[1] < men:
            men = temp[1]
    princ.append(temp[:])
    temp.clear()

    continuar = str(input('Deseja incluir mais dados? [S/N]: ')).upper().strip()[0]
    while continuar not in 'NS':
        print('Opção inválida!')
        continuar = str(input('Digite "S" para CONTINUAR ou "N" para ENCERRAR o processo: ')).upper().strip()[0]
    if continuar == 'N':
        break
    print('-' * 40)

print('=' * 40)
print(f'Foram cadastradas {len(princ)} pessoas!')
print(f'O maior peso é {mai:.3f}kg. Peso de', end=' ')
for p in princ:
    if p[1] == mai:
        print(f'[{p[0]}]', end=' ')
print()
print(f'O menor peso é {men:.3f}kg. Peso de', end=' ')
for p in princ:
    if p[1] == men:
        print(f'[{p[0]}]', end=' ')
print()
print('=' * 40)