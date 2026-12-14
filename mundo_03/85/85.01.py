# Crie um programa onde o usuário possa digitar sete valores numéricos e cadastre-os em uma lista única que mantenha separados os valores pares e ímpares. No final, mostre os valores pares e ímpares em ordem crescente.

lista_numeros_01 = list()
lista_pares_01 = list()
lista_impares_01 = list()

print('=' * 50)
for i in range (0,7):
    numero01 = int(input('Digite um número: '))
    print('-' * 50)

    if numero01 % 2 == 0:
        lista_pares_01.append(numero01)
    else:
        lista_impares_01.append(numero01)

lista_pares_01.sort()
lista_impares_01.sort()
lista_numeros_01.append(lista_pares_01)
lista_numeros_01.append(lista_impares_01)

print(f'Os números pares digitados foram: {lista_numeros_01[0]}')
print(f'Os números ímpares digitados foram: {lista_numeros_01[1]}')
print('=' * 50)