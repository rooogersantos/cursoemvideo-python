# Crie um programa que leia uma quantidade de dinheiro em RS e converta em USS.
real = float(input('Informe a quantidade dinheiro que você possui em reais: R$'))

dolar = real / 5.19

print()
print(f'Quantidade em dólares: US$ {dolar:.2f}')