# Escreva um programa que leia a velocidade de um carro. Se ele ultrapassar 80km/h, mostre uma mensagem dizendo que ele foi multado. A multa vai custar R$7,00 por cada km acima do limite.

velocidade2 = float(input('Velocidade lida: '))
print()

if velocidade2 > 80:
  multa2 = (velocidade2 - 80) * 7.00
  print(f'Velocidade: {velocidade2:.2f}km/h.')
  print('VOCÊ ULTRAPASSOU O LIMITE DE VELOCIDADE PERMITIDA! FOI MULTADO!!')
  print(f'Valor da multa: R${multa2:.2f}.')
else:
  print(f'Velocidade: {velocidade2:.2f}km/h.')
  print(f'Velocidade dentro do valor permitido! Continue dirigindo com segurança!')