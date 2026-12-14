# Faça um programa que ajude um jogador da MEGA SENA a criar palpites. O programa vai perguntar quantos jogos serão gerados e vai sortear 6 números entre 1 e 60 para cada jogo, cadastrando tudo em uma lista composta.

import random
import time
lista_apostas = []

print('=' * 40 )
print('            JOGO DA MEGA SENA'           )
print('=' * 40 )
jogadas = int(input('Quantos jogos você deseja fazer? '))

for a in range(0, jogadas):
    aposta = []
    for b in range(0, 6):
        numero = random.randint(1, 60)
        while numero in aposta:
            numero = random.randint(1, 60)
        aposta.append(numero)
        aposta.sort()
    lista_apostas.append(aposta)

print('=' * 40 )
print("Eis aqui as apostas geradas: ")
for c in range (0, jogadas):
    print('-' * 40 )
    print(f'Jogo {c+1}: {lista_apostas[c]}')
    time.sleep(1)
print('=' * 40 )
print('               BOA SORTE!               ')
print('=' * 40 )