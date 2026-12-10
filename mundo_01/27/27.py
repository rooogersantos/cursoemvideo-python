# 27. Faça um programa que leia o nome completo de uma pessoa, mostrando em seguida o primeiro e o último nome separadamente

nome5 = input('Digite seu nome: ').strip()
nome6 = nome5.split()

print()
print('Prazer em conhecê-lo!!!')
print(f'O seu primeiro nome é {nome6[0]}.')
print(f'O seu último nome é {nome6[len(nome6)-1]}.')