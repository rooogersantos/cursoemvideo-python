# A confederação Nacional de Natação precisa de um programa que leia o anos de nascimento de um atleta e mostre sua category, de acordo com a idade:

# Até 9 anos: MIRIM
# Até 14 anos: INFANTIL
# Até 19 anos: JUNIOR
# Até 20 anos: SÊNIOR
# Acima: MASTER

from datetime import date

ano_nasc = int(input('Informe o ano de nascimento do atleta: '))
ano = date.today().year
idade = ano - ano_nasc

print(f'O atleta tem {idade} anos.')
if idade <= 9:
   print(f'Categoria: MIRIM.')
elif idade <= 14:
   print(f'Categoria: INFANTIL.')
elif idade <= 19:
   print(f'Categoria: JÚNIOR.')
elif idade <= 25:
   print(f'Categoria: SÊNIOR.')
else:
   print(f'Categoria: MASTER.')