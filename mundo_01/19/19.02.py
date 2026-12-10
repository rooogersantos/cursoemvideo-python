# Um professor quer sortear um dos seus quatro alunos para apagar o quadro. Faça um programa que ajude ele, lendo o nome deles e escrevendo o nome escolhido.

import random
alunos = []

for i in range(4):
   nome = input(f"Digite o {i+1}º nome da lista: ").upper()
   alunos.append(nome)

escolhido = random.choice(alunos)

print(f'O(A) escolhido(a) para apagar o quadro é: {escolhido}!')