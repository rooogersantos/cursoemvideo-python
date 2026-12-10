# Crie um programa que leia o nome completo de uma pessoa e mostre:

# O nome com todas as letras maiúsculas;
# O nome com todas as letras minusculas;
# Quantas letras tem ao todo (sem os espaços);
# Quantas letras tem o primeiro nome.

nome = input('Digite um nome completo: ').strip()
print()

print(f'Apenas maiúsculas {nome.upper()}.')
print(f'Apenas minúsculas {nome.lower()}.')
print()
print(f'O nome completo contém {format(len(nome)-nome.count(' '))} letras.')
print()
print(f'Seu primeiro nome tem {nome.find(' ')} letras.')