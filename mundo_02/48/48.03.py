# Faça um programa que calcule a soma entre todos os números ímpares e que são múltiplos de 3 e que se encontrem no intervalo entre 1 e 500.

soma3 = 0
cont3 = 0

for i in range(1, 500, 2):
    if i % 3 == 0 and i % 2 == 1:
        soma3 += i
        cont3 += 1
print(f'A soma de todos os números ímpares divisíveis por 3 entre 1 e 500 é {soma3}.')
print(f'Há {cont3} números com essas características entre 1 e 500.')