# 34. Escreva um programa que pergunte o salário de um funcionário e calcule o valor de seu aumento. Para salários superiores a RS2500,00, calcule um aumento de 10%. Para os inferiores ou iguais, o aumento é de 15%.

salario_atual2 = float(input('Informe o salário do colaborador: '))
print()

if salario_atual2 > 2500:
   salario_aumento2 = salario_atual2 + (salario_atual2 * 0.10)
else:
   salario_aumento2 = salario_atual2 + (salario_atual2 * 0.15)

print(f'Valor do salário com aumento R${salario_aumento2}.')