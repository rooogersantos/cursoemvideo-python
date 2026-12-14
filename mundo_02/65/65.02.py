# Crie um programa que leia vários números inteiros pelo teclado. No final da execução, mostre a média entre todos os valores e qual foi o maior e o menor valores lidos. O programa deve perguntar ao usuário se ele quer ou não continuar a digitar valores.

continuar = 'S'
soma04 = media04 = entradas04 = maior04 = menor04 = 0

while continuar in 'S':
    numero04 = int(input('Digite um número inteiro: '))
    soma04 += numero04
    entradas04 += 1
    continuar = input('Deseja digitar mais algum número? [S/N]? ').upper().strip()
    print()

    if entradas04 == 1:
        maior04 = menor04 = numero04
    else:
        if numero04 > maior04:
            maior04 = numero04
        elif numero04 < menor04:
            menor04 = numero04

    while continuar != 'S' and continuar != 'N':
        print('Opção inválida!')
        continuar = input('Digite "S"(para continuar) ou "N"(para finalizar):').upper().strip()
        print()

media04 = soma04 / entradas04
print(f'A média dos números digitados é {media04:.2f}.')
print(f'O maior número digitado é {maior04}.')
print(f'O menor número digitado é {menor04}.')