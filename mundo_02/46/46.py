# 46. Faça um programa que mostre na tela uma contagem regressiva para o estouro de fogos de artificio, indo de 10 até 0 com um pausa de 1 segundo entre eles.

from time import sleep

for cont in range(10, -1, -1):
   print(f'{cont}')
   sleep(1)
print('FELIZ ANO NOVO!')