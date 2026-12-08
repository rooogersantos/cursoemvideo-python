# Faça um programa que leia a largura e a altura de uma parede em m²
# e calcule a quantidade de tinta necessária para pintá-la sabendo
# que cada L de tinta pinta 2,00m².

largura = float(input('Digite a largura da parede: '))
altura = float(input('Digite a altura da parede: '))

area = largura * altura
tinta = area/2

print(f'Serão necessários {tinta:.2f}L de tinta para pintar a parede.')