# Crie um programa que faça o computador jogar Jokenpô com você (oi?)

import random

print('Bem vindo!')
print('Vamos jogar JOKENPÔ?')

numero_randomico = random.randint(1, 3)
chute = int(input('''Digite um número:

1 - Pedra
2 - Papel
3 - Tesoura

Chute:'''))

if (chute == 1 and numero_randomico == 3) or (chute == 2 and numero_randomico == 1) or (chute == 3 and numero_randomico == 2):
  if chute == 1:
    print('Sua escolha: PEDRA')
    print('Escolha do jogo: TESOURA')
    print('Parabéns! Você venceu!!!')
  elif chute == 2:
    print('Sua escolha: PAPEL')
    print('Escolha do jogo: PEDRA')
    print('Parabéns! Você venceu!!!')
  else:
    print('Sua escolha: TESOURA')
    print('Escolha do jogo: PAPEL')
    print('Parabéns! Você venceu!!!')

elif (chute == 1 and numero_randomico == 2) or (chute == 2 and numero_randomico == 3) or (chute == 3 and numero_randomico == 1):
  if chute == 1:
    print('Sua escolha: PEDRA')
    print('Escolha do jogo: PAPEL')
    print('Que pena... Você perdeu!!!')
  elif chute == 2:
    print('Sua escolha: PAPEL')
    print('Escolha do jogo: TESOURA')
    print('Que pena... Você perdeu!!!')
  else:
    print('Sua escolha: TESOURA')
    print('Escolha do jogo: PEDRA')
    print('Que pena... Você perdeu!!!')

else:
  if chute == 1 and numero_randomico == 1:
    print('Sua escolha: PEDRA')
    print('Escolha do jogo: PEDRA')
    print('Vish... Empatamos!')
  elif chute == 2 and numero_randomico == 2:
    print('Sua escolha: PAPEL')
    print('Escolha do jogo: PAPEL')
    print('Vish... Empatamos!')
  elif chute == 3 and numero_randomico == 3:
    print('Sua escolha: TESOURA')
    print('Escolha do jogo: TESOURA')
    print('Vish... Empatamos!')