# Crie um programa onde o usuário possa digitar sete valores numéricos e cadastre-os em uma lista única que mantenha separados os valores pares e ímpares. No final, mostre os valores pares e ímpares em ordem crescente.

lista_numeros_02 = [[],[]]

print('=' * 50)
for i in range (0,7):
    numero02 = int(input('Digite um número: '))
    print('-' * 50)

    if numero02 % 2 == 0:
        lista_numeros_02[0].append(numero02)
    else:
        lista_numeros_02[1].append(numero02)

lista_numeros_02[0].sort()
lista_numeros_02[1].sort()

print(f'Os números pares digitados foram: {lista_numeros_02[0]}')
print(f'Os números ímpares digitados foram: {lista_numeros_02[1]}')
print('=' * 50)