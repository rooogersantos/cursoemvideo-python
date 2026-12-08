# Faça um programa que leia o salário de um funcionário e mostre seu novo valor com um aumento de 15%.

salario = float(input('Digite o salário: R$'))

salario_aumento = salario + (salario * 0.15)

print()
print(f'O valor do salário com aumento é: R${salario_aumento:.2f}')