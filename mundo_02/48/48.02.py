# Faça um programa que calcule a soma entre todos os números ímpares e que são múltiplos de 3 e que se encontrem no intervalo entre 1 e 500.

soma2 = 0

for i in range(3, 500, 6):
    if i % 3 == 0 and i % 2 == 1:
        soma2 = soma2 + i
print(f'A soma de todos os números ímpares divisíveis por 3 entre 1 e 500 é {soma2}')