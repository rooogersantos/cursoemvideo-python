# Escreva um programa que pergunte a quantidade de Km percorridos por um carro alugado e a quantidade de dias pelos quais ele foi alugado. Calcule o preço a pagar, sabendo que o carro custa RS60,00 por dia e RS0,15 por Km rodado.

dias = int(input('Por quantos dias o carro foi alugado? '))
km = float(input('Quantos km foram percorridos? '))

aluguel = (dias * 60) + (km * 0.15)

print(f'Valor a pagar: R${aluguel:.2f}')