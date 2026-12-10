#31. Desenvolva um programa que pergunte a distância de uma viagem em km. Calcule o preço da passagem, cobrando RS0,50 por km para viagens de até 200km e RS0,45 para viagens mais longas.

distancia_viagem = float(input('Digite a distância da viagem em km: '))
print()

if distancia_viagem < 200:
   valor_passagem = distancia_viagem * 0.50
   print(f'Valor da passagem = R${valor_passagem:.2f}')
else:
   valor_passagem = (200 * 0.50) + ((distancia_viagem - 100) * 0.45)
   print(f'Valor da passagem = R${valor_passagem:.2f}')