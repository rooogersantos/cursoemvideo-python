# Refaça o desafio da tabuada usando um laço for (já fiz)

numero2 = int(input('Digite um número inteiro: '))

for c in range(1, 11):
   print(f'{numero2} x {c:2} = {numero2 * c:3}')