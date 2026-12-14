# Refaça o desafio da tabuada usando um laço for (já fiz)

numero1 = int(input('Digite um número inteiro: '))

for c in range(1, 11):
   print(f'{numero1} x {c:2} = {numero1 * c:3}')