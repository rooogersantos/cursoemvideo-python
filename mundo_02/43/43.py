# Desenvolva uma lógica que leia o peso e altura de uma pessoa, calcule seu IMC e mostre seu status, de acordo com a tabela abaixo:

# Abaixo de 18.5: Abaixo do peso
# Entre 18.5 e 25: Peso ideal
# 25 até 30: Sobrepeso
# 30 até 40: Obesidade
# Acima de 40: Obesidade mórbida

print('-=' * 20)
print('IDENTIFICADOR DE IMC')
print('-=' * 20)

peso = float(input('Digite o seu peso: '))
print('-=' * 20)
altura = float(input('Digite a sua altura: '))
print('-=' * 20)

imc = peso / (altura * altura)

if imc < 18.5:
   print(f'IMC = {imc:.2f}. ABAIXO DO PESO')
elif imc <= 25:
   print(f'IMC = {imc:.2f}. PESO IDEAL')
elif imc <= 30:
   print(f'IMC = {imc:.2f}. SOBREPESO')
elif imc <= 40:
   print(f'IMC = {imc:.2f}. OBESIDADE')
elif imc > 40:
   print(f'IMC = {imc:.2f}. OBESIDADE MÓRBIDA')
print('-=' * 20)
