# Crie um programa que leia o nome completo de uma pessoa e mostre:

# O nome com todas as letras maiúsculas;
# O nome com todas as letras minusculas;
# Quantas letras tem ao todo (sem os espaços);
# Quantas letras tem o primeiro nome.

nome1 = input('Digite um nome completo: ')

print()
print(f'Apenas maiúsculas: {nome1.upper()}')
print(f'Apenas minúsculas: {nome1.lower()}')

print()
total_letras = len(nome1)
total_espacos = nome1.count(' ')
total_sem_espacos = total_letras - total_espacos
print(f'O nome completo contém {total_sem_espacos} caracteres.')

print()
lista1 = nome1.split()
print(f'O primeiro nome é {lista1[0]} e contém {len(lista1[0])} letras.')