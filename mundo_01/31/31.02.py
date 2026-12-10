#31. Desenvolva um programa que pergunte a distância de uma viagem em km. Calcule o preço da passagem, cobrando RS0,50 por km para viagens de até 200km e RS0,45 para viagens mais longas.

distancia_viagem2 = float(input('Digite a distância da viagem em km: '))
print()

if distancia_viagem2 < 200:
   valor_passagem2 = distancia_viagem2 * 0.50
   print(f'Valor da passagem = R${valor_passagem2:.2f}')
else:
   valor_passagem2 = distancia_viagem2 * 0.45
   print(f'Valor da passagem = R${valor_passagem2:.2f}')