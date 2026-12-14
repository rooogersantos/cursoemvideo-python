# Crie um programa que leia duas notas de um aluno e calcule sua média, mostrando uma mensagem no final de acordo com amédia atingida:

# Média abaixo de 5.0: REPROVADO
# Média entre 5.0 e 6.9: RECUPERAÇÃO
# Média 7.0 ou superior: APROVADO

nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))
print()

nota_final = (nota1 + nota2)/2

if nota_final < 5.0:
   print(f'Média final: {nota_final}. REPROVADO!')
elif nota_final < 7:
   print(f'Média final: {nota_final}. RECUPERAÇÃO!')
else:
   print(f'Média final: {nota_final}. APROVADO!')