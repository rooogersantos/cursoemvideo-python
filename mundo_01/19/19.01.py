# Um professor quer sortear um dos seus quatro alunos para apagar o quadro. Faça um programa que ajude ele, lendo o nome deles e escrevendo o nome escolhido.

import random

alunos1 = ['Alberto', 'Alice', 'João', 'Susana']

escolhido = random.choice(alunos1)

print(f'O(A) escolhido(a) para apagar o quadro é: {escolhido}!')